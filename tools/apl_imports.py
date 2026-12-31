#!/usr/bin/env python3
"""Regenerate docs/modules/apl-imports.md from the APL carve set.

Usage (repo root or anywhere; paths are local to the analysis workspace):

    python tools/apl_imports.py <path-to-fatout/apl> [--fatout <path-to-fatout>]
                                [--configs <path-to-fatout/apl-config>]
                                [--out docs/modules/apl-imports.md]

Reads every .exe/.dll in the two carve dirs (pefile), recomputes sha256 and
import-directory counts, detects the IPI ExtIF domains each binary binds, and
renders the page. Roles/confidence/mystery verdicts are curated analyst input
kept in ROLES/MYSTERY below — update them there, the rest is generated.
"""
import argparse
import datetime
import hashlib
import os
import re
import sys

import pefile

# Imports we consider "plumbing" and omit from the per-binary column.
NOISE = re.compile(r"^(COREDLL|msvcr90d?|OLEAUT32|WINSOCK)\.dll$", re.I)
IPI_RE = re.compile(rb"IPI_([A-Za-z0-9_]{2,24})ExtIF")
IPI_SKIP = {"Unknown", "ExtIFBase", "Base", "MsgParser"}

# curated: name -> (role one-liner, confidence)
ROLES = {
    # ---- executables (all live at the APL root = \SD2\APL) ----
    "ADB.exe": ("**A**ddress-**B**ook **D**atabase service: contact store "
                "on SD/HDD5, BT phonebook download, phoneme generation, vCard "
                "import/export", "high"),
    "AMM.exe": ("Audio Mode Manager — audio source arbitration and path state "
                "machine", "high"),
    "AndroidAuto.exe": ("Android Auto head-unit application (projected UI)", "high"),
    "BT.exe": ("Bluetooth stack manager: pairing, HFP/PBAP/A2DP orchestration", "high"),
    "Browser.exe": ("In-car browser service on the WebKit engine", "high"),
    "CommManager.exe": ("Connectivity manager ('Communicator' domain): DNS, TLS/"
                        "cert stores, firewall filters, internet-service requests", "high"),
    "Communication.exe": ("Telephony/eCall HMI layer (`sEmergencyCall__PSAPHMIInfo`/"
                          "`sBTDevice__SAPDeviceInfo` RTTI; owns `IPI_CommunicationExtIF`) "
                          "— accessory duties actually sit with DiPO/iAP "
                          "([Connectivity](../connectivity.md#bluetooth)); original "
                          "hub reading: iPod/iAP + BT device "
                          "event wiring to the HMI", "medium"),
    "DIMManager.exe": ("Driver Information Manager display service (see "
                       "[DIMManager report](DIMManager.md))", "high"),
    "DLNA.exe": ("DLNA media server/renderer", "high"),
    "DTS.exe": ("DataServer: USB data import/export, GPX/VUPX route transfer, "
                "SWDL module data", "high"),
    "DTV.exe": ("Digital TV tuner service", "high"),
    "DiPO.exe": ("iPod/iPhone screen-mirroring host (MFi): UI/audio/video bridge "
                "with device, BT/USB device gating", "high"),
    "Diag.exe": ("Diagnostics master — virtual ECU (~290 UDS handlers), flash "
                 "executor, 14-domain fan-out hub, workshop data terminal "
                 "([report](Diag.md))", "high"),
    "FIM.exe": ("Service-backend/telematics hub proxy: `FIM_CmdClient`/`HubClient` "
                "TCP, `FIMSendChart` telemetry (`CodeFingerPrint`, `SwdlKeyInfo`), "
                "service history, encrypted NVM via UBIQ `SecureFileManagerLib` — "
                "**not** an install manager "
                "([correction](../store-install-chain.md#corrections-forced-by-this-pass))", "high"),
    "FileCleaner.exe": ("Bulk asynchronous file/partition delete service "
                        "(keeps deletes off app threads)", "high"),
    "HFDebugIF.exe": ("Hands-free audio debug socket server (echo-canceller/mic "
                      "tuning data to a service tool)", "high"),
    "MapUpdate.exe": ("Map update service (SD/OTA map packages)", "high"),
    "Messaging.exe": ("SMS/e-mail messaging service", "high"),
    "OTAManager.exe": ("OTA package manager (uses InstallDataValidationLib)", "high"),
    "Player.exe": ("Media player (USB/DVD, Gracenote tagging via gnsdk_*)", "high"),
    "QtArbiter.exe": ("Qt app lifecycle + package manager (report "
                      "maintained separately)", "high"),
    "QtPreloader.exe": ("Qt runtime pre-warm helper: instantiates QML/network/"
                        "media objects before first app launch", "high"),
    "RSM.exe": ("Resource Manager: memory-budgeted app-start admission using "
                "`NATIVE_MANIFEST.ini`", "high"),
    "Radio.exe": ("AM/FM/DAB radio tuner service", "high"),
    "TEL.exe": ("Telephony (HFP) service", "high"),
    "TOM.exe": ("Tiny Output Manager — audio output-path control on the Resona "
                "amp/DSP (Sub-CPU)", "high"),
    "Telematics.exe": ("Telematics/connected-services app (IP command bus)", "high"),
    "UGW.exe": ("Update Gateway — K2L/UDS-over-TCP client relaying workshop UDS "
                "into `IPI_Diag` (**this APL build relays `RequestUds`/responses "
                "only** — `TransferData`/`SecurityUnlock` are recovery-bank UGW "
                "strings, W7 diff; [store chain](../store-install-chain.md), "
                "[Diag report §UDS lane](Diag.md#uds-lane-answers-oq26)); also "
                "forwards device 'updated' notifications over MOST/K2L", "high"),
    "WLAN.exe": ("Wi-Fi façade for the TEM-hosted radio — every AP/STA op "
                 "round-trips as a Telema command (`Telema->WLAN`); no local "
                 "802.11 stack ([Connectivity](../connectivity.md#wlan))", "high"),
    "WatchDog.exe": ("Software watchdog: monitors worker threads per priority, "
                     "detects and fixes stalls", "high"),
    "mdns.exe": ("Apple mDNSResponder daemon (Bonjour; `_airplay` etc.)", "high"),
    # ---- OEM / support DLLs ----
    "APDManagerLib.dll": ("NAPDM accessory-device manager client (device info/"
                          "diagnosis/remote settings over BT SPP)", "medium"),
    "AndroidAutoAdapter.dll": ("Android Auto transport adapter (USB + TLS)", "high"),
    "DiPOAdapter.dll": ("DiPO audio/video adapter: wave-in/out, H264, MFi "
                        "challenge glue", "high"),
    "DipoClient.dll": ("Apple Accessory SDK client: iAP2/Bonjour, H264 video to "
                       "UI, HID to device, Siri requests", "high"),
    "EtFacadeLib.dll": ("Error-tolerant search facade (NTG5.0 'Et' family)", "high"),
    "EtSgstLib.dll": ("Suggestion/history search engine (SGST, over EtSqLib)", "high"),
    "EtSqLib.dll": ("SQLite port (`sq*` API) for the Et family", "high"),
    "EtlrntLib.dll": ("Error-tolerant (fuzzy) search core", "high"),
    "IVIExtension.dll": ("Qt IVI plugin for CE — platform services bridge into "
                         "Qt apps", "high"),
    "InstallDataValidationLib.dll": ("OTA install gate: `StartValidation`/"
                                     "`SwCompatibleCheck{,ForOTA}` — **declared "
                                     "version-compat only, zero crypto strings** "
                                     "(signature check lives elsewhere; W7 hunt)", "high"),
    "MOST_ML_API.dll": ("MOST Media-Library API client", "high"),
    "NVCardParserLib.dll": ("vCard parser (used by ADB/Messaging/TEL)", "high"),
    "QtGestureLib.dll": ("Gesture support layer for Qt UIs", "high"),
    "QtIPCCommLib.dll": ("Qt IPC communication helper", "high"),
    "QtRemote.dll": ("Qt Tools remote-debugger module (ships with qt5)", "high"),
    "QtUICommonLib.dll": ("Common Qt UI helpers", "high"),
    "QtVictoriaIF.dll": ("Qt <-> Victoria platform integration bridge (see "
                         "[import graph](import-graph.md))", "high"),
    "RTPLib.dll": ("RTP/UDP streaming client-server library", "high"),
    "RemoteAccessLib.dll": ("DfT remote-access socket server (`RAL_*` packet "
                            "receiver/transmitter)", "medium"),
    "XMLParser.dll": ("XML parsing utility library", "high"),
    "bsPatchLib.dll": ("BSDiff/bzip2 binary patcher for updates", "high"),
    "customizedMalloc.dll": ("Allocator shim: WebKit WTF fastMalloc overriding "
                             "malloc/calloc/realloc/free + OOM callbacks", "high"),
    "dnssd.dll": ("Apple Bonjour client library", "high"),
    "mpp.dll": ("Nuance ASR embedded speech-engine component (over "
                "`vocon3200_base.dll`)", "medium"),
    "npvolvo.dll": ("NPAPI plugin bridging WebKit <-> native (day/night, vehicle "
                    "speed, route, IP radio)", "high"),
    "wceshunt.dll": ("WinCE compatibility shunt (ANSI/WCE API forwarding, CRT "
                     "bridges)", "high"),
    "qtcontacts_victoria.dll": ("Qt Mobility contacts backend (Victoria IF)", "high"),
    "qtposition_victoria.dll": ("Qt position backend (Victoria IF)", "high"),
    "qtsensors_victoria.dll": ("Qt sensors backend (Victoria IF)", "high"),
    "victoriaengine_ng.dll": ("Qt Multimedia backend — 'victoriaengine_ng' "
                              "media engine", "high"),
}

THIRD_PARTY = [
    ("Qt5* (22 DLLs)", "Qt 5.1 for WinCE/ARM framework (Core/Gui/Widgets/Qml/"
     "Quick/WebKit/…)"),
    ("Qt0{Contacts,Organizer,Versit,VersitOrganizer}.dll", "Qt Mobility modules"),
    ("WebKit.dll (18 MB)", "WebKit browser engine (paired with npvolvo.dll, "
     "flashlite4_arm.dll)"),
    ("flashlite4_arm.dll", "Macromedia/Adobe Flash Lite 4"),
    ("gnsdk_*.dll (6)", "Gracenote SDK (music recognition/playlist)"),
    ("icu*.dll / icudt42l.dat", "IBM ICU (i18n)"),
    ("libeay32.dll / ssleay32.dll / openssl.cnf", "OpenSSL (WinCE build)"),
    ("zlibce.dll / pthreads.dll / msvcr90.dll", "WinCE runtime libraries"),
    ("dnssd.dll (carved above)", "Apple Bonjour client"),
]

MYSTERY = """\
## Mystery verdicts

| Name | Verdict | Confidence |
|---|---|---|
| `ADB.exe` (2.9 MB) | Address-**Book** **D**atabase service — *not* Android Debug Bridge | high |
| `TOM.exe` | **T**iny **O**utput **M**anager — Resona amp/DSP audio-path control | high |
| `DiPO.exe` + `DiPOAdapter.dll` + `DipoClient.dll` | iPod/iPhone MFi screen-mirroring stack | high |
| `customizedMalloc.dll` | System-wide allocator shim; loaded by `WebKit.dll`, `pthreads.dll`, `icu.dll`, `wceshunt.dll` | high |
| `WatchDog.exe` | Software thread watchdog with detect/fix cycles | high |
| `RSM.exe` | Resource Manager — memory admission control for app starts | high |
| `QtPreloader.exe` | Qt runtime pre-warming helper | high |
| `mdns.exe` | Apple mDNSResponder (Bonjour) daemon | high |
| `FileCleaner.exe` | Asynchronous bulk-delete service | high |

**ADB.exe** — source paths `C:\\SPAIHU\\M-CPU\\ADB\\src\\DataManager\\DBDatabase\\…`,
database paths `\\HDD5\\AddressBook\\Phoneme*\\ADB_MST_*.DB`, imports
`NVCardParserLib.dll` + `Phonetizer.dll` + BT PBAP callbacks, and
`IPI_TEL::SubscribeADBDownloadStatus` (the phonebook-download progress API)
make this the contacts/address-book backend; the `ADB` IPI domain is its
command surface. The acronym collision with Android Debug Bridge is coincidental.

**TOM.exe** — source path `C:\\SPAIHU\\M-CPU\\TOM\\src\\TinyOutputManager\\AudioPathControl\\TinyOutputManager.cpp`
and the log line `[TOM][IF:OUT]RN_TinyOutputInterface_NotifyChangeAudioPath`:
a thin IPI-facing controller (`IPI_TOMExtIF`) that switches output paths on the
Resona audio DSP via `RNCommLib` (Sub-CPU link).

**DiPO stack** — `DipoClient.dll` embeds Apple's AccessorySDK
(`AccessorySDK/Support/*.c`, HTTPServer, Bonjour `_airplay` advertiser,
`Events-*-Encryption-Key` iAP2 session keys) and exports the media plumbing:
`dipo_adapter_send_h264_to_src_filter`, `dipo_command_request_siri`,
`dipo_send_hid_report`. `DiPOAdapter.dll` supplies the wave-in/out + MFi
challenge (`DiPOAtcController::WriteChallengeDataMFi`); `DiPO.exe` is the UI
host (screen mirroring, night mode, touch routing). "DiPO" reads as *Digital
iPod*; it appears in the diagnostic fan-in simply as an IPI client (its own
domain, not the `DIAG` one).

**customizedMalloc.dll** — exports both the WebKit allocator
(`fastMalloc/fastFree/fastMallocStatistics`, WTF `fastMallocMatchFailed`) and
plain `malloc/calloc/realloc/free` overrides plus `setShowOutOfMemoryWebViewCallback`.
The APL byte-search found the import-table string only in: `WebKit.dll`,
`pthreads.dll`, `icu.dll`, `wceshunt.dll` — i.e. the WebKit/Browser family and
the runtime shunts pull the shim; native UICommonLib apps do not.

**WatchDog.exe** — 9 KB, `COREDLL`-only; log vocabulary
`[WDT][CreaateMonThread]` (sic), `Monitor Information [Detect] [Recover] [Fix]`,
per-priority `SW-Cnt/Interval/CheckCnt/FixCnt` — a software watchdog supervising
worker threads and refreshing/restarting them.

**RSM.exe** — PDB `ResourceManager\\RSM\\RSM.pdb`; owns `IPI_ResourceManagerExtIF`;
reads `\\SD2\\APL\\RES\\NATIVE_MANIFEST.ini` and posts
`MM_ChartJudgeAppStartEvent`/`MM_ChartJudgeQtAppStartEvent` — the gate that
decides whether an app fits in memory (see manifest section).

**QtPreloader.exe** — 17 KB; imports Qt5 Quick/Multimedia/Network/Xml plus
`IVIExtension.dll`; embedded QML says *"Qt preLoader app is running.."* — it
warms the Qt runtime/first-launch cost for Qt tile apps.

**mdns.exe** — Apple's mDNSResponder port (`mDNSPlatform*`, `AF_DNSSD`, registry
`SOFTWARE\\Apple Inc.\\Bonjour\\…`). `DipoClient.dll` references
`\\SD2\\APL\\mdns.exe`, so the accessory stack expects it as the shared responder.

**FileCleaner.exe** — owns `IPI_FileCleanerExtIF`; classes
`FileCleaner{HiPriority}FileDeleteThread`, `FileCleanerPartitionInfo` — deferred
mass-deletion (OTA staging, address-book rebuilds) off the app threads.

Honourable mentions: `CommManager.exe` vs `Communication.exe` are *not* the same
layer — the former is the TLS/DNS/firewall *Communicator*, the latter the
iPod/BT accessory hub; `UGW.exe` is a MOST-bus gateway (K2L init, `NMOSTSystem`,
placeholder export `NotifyXXXXUpdated`); `FIM.exe` gates USB mounts into the
map-update backup/activate flow; `HFDebugIF.exe` streams echo-canceller debug
data to a service tool at TCP `198.18.34.1`; `mpp.dll` is Nuance ASR
("Nuance Communications, Inc. ASR Embedded Development System", PCRE) over
`vocon3200_base.dll`; the `Et*` DLLs are the NTG5.0 *error-tolerant* search
family (`EtSqLib` = SQLite, `EtSgstLib` = suggestions) behind ADB's fuzzy search.
"""

MANIFEST = """\
## Config and manifest inventory

Carved configs live locally under `fatout/apl-config/` (32 files). Full APL
tree inventory (from the cycle-safe walk): 4 `.ini`, 26 `.xml`, 2 `.conf`,
0 `.json`. There is **no `ManifestFile.ini` anywhere in APL** — the OEM native
apps are described by `NATIVE_MANIFEST.ini`, and `ManifestFile.ini` belongs to
Qt *packages* installed under `\\HDD7\\Qt\\` (see below).

| File | Owner (evidence) | Role |
|---|---|---|
| `RES/NATIVE_MANIFEST.ini` (20.9 KB, Shift-JIS comments) | `RSM.exe` reads `\\SD2\\APL\\RES\\NATIVE_MANIFEST.ini` | native app manifest + RSM memory policy |
| `RES/HTTP_CONFIG.ini`, `RES/MSG_CONFIG.ini` | DataServer/DTS paths | HTTP client + messaging config |
| `Telematics/IPCommandBus.ini` | `CommManager.exe`, `Telematics.exe` (`SD2\\APL\\RES\\Telematics\\IPCommandBus.ini`) | telematics IP command bus |
| `DlnaConfig.xml` | `DLNA.exe` | DLNA device description |
| `env_*.xml`, `parameter*.xml` | Browser/WebKit | WebKit env/params |
| `*_template.xml` (19, 13–45 B) | Telematics/Messaging | notification payload templates |
| `MimeTypeMemUsage.conf`, `fonts.conf` | WebKit | memory/font config |

### `NATIVE_MANIFEST.ini` (the *native* app manifest)

INI-like, `#` comments in Shift-JIS, two regions delimited by
`START CONFIG … END CONFIG` and `START MANIFEST … END MANIFEST`. The CONFIG
block is the RSM memory policy (values in MB/ticks:
`periodicTimer_Normal`, `periodicTimer_MemoryDepletion`,
`memoryDepletion_Threshold1/2`, `memoryRestoration_Threshold`,
`releaseMemoryResponseTimer`, `restartMemoryTimer`, `memorySpeech_Threshold`).
The MANIFEST block is `*****`-separated records, one row per (app, functionID):

| Field | Meaning (from the file's own comments) |
|---|---|
| `applicationName` | app name (matches IPILib's app registry) |
| `applicationID` | numeric app id |
| `functionID` | function/feature id gated by this record |
| `category` | 1 Navi · 2 Media · 3 Phone · 4 Extra · 5 Tile-only/other |
| `priorityPoint` | arbitration priority |
| `minimumRequiredMemorySize` | MB required to start (RSM admission) |
| `facade` | 1 = blocking entry: refuse *other* apps while this runs |

### `ManifestFile.ini` (Qt tile apps) — OpenIHU docs vs reality

The OpenIHU packaging format **is real and unit-verified**: `QtArbiter.exe`
contains `QtArbiterPackageManagerPhase_ReadManifestFile`, the literal string
`ManifestFile.ini` beside package paths `\\HDD7\\Qt` / `\\HDD7\\apl.del`, and
parses the keys `[Common] FormatVersion, PackageID, PartNumber, ApplicationName,
QtVersionRequirement, ApplicationCategory, AudioOutputPriority,
ApplicationVersion, UseApplicationMemory, ViewProcessName, IconPath, IconPathOTA,
IconPathMinimized, AppIcon` and `[TTS*] ApplicationNameTTS`. The doc generator's
`LegacyName, EnableMaximizedTile, [Framework] BuildVersion/IhuGenerations/
AppStatus/EnableAnalytics, ProjectApplicationName` were **not** found as strings
in the unit's parser — extras it ignores. No `ManifestFile.ini` exists in APL:
APL is the OEM partition; tile-app manifests arrive with installed packages.

"""


def scan(path):
    data = open(path, "rb").read()
    r = {"sha": hashlib.sha256(data).hexdigest(), "size": len(data),
         "imports": {}, "domains": set()}
    for m in IPI_RE.finditer(data):
        dom = m.group(1).decode()
        if dom not in IPI_SKIP:
            r["domains"].add(dom)
    pe = pefile.PE(data=data, fast_load=True, max_symbol_exports=0x100000)
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
    for ent in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
        r["imports"][ent.dll.decode("ascii", "ignore")] = len(ent.imports)
    return r


def fmt_imports(imports, cap=5):
    items = sorted(((k, v) for k, v in imports.items() if not NOISE.match(k)),
                   key=lambda x: -x[1])
    if not items:
        items = sorted(imports.items(), key=lambda x: -x[1])
    parts = ["`%s:%d`" % (k.rsplit(".", 1)[0], v) for k, v in items[:cap]]
    if len(items) > cap:
        parts.append("+%d" % (len(items) - cap))
    return " ".join(parts)


def render(rows, apl, fatout, cfg):
    ts = datetime.datetime.now(datetime.timezone.utc)
    out = []
    out.append("# APL binary import map\n")
    out.append('??? warning "Generated file — do not edit by hand"')
    out.append("    Regenerate: `python tools/apl_imports.py <fatout/apl> "
               "--fatout <fatout> --configs <fatout/apl-config>` "
               "(`generated %s`)." % ts.strftime("%Y-%m-%dT%H:%M:%SZ"))
    out.append("")
    out.append(
        "Evidence base: IHU 3.2 **APL** partition (FAT32, partition 3 of the "
        "eMMC image, base LBA 3145728 = the OEM app partition, runtime "
        "`\\SD2\\APL`). Carves and sha256s live locally under "
        "`fatout/apl/` (54 binaries + configs in `fatout/apl-config/`) and "
        "`fatout/` (7 earlier carves); none are stored in this repo. Import "
        "and export data: `pefile` import directories; role strings: ASCII/"
        "UTF-16 string triage of the carves. See [methodology](../methodology.md).")
    out.append("")
    out.append(
        "APL holds one flat app directory (LFN dir names decode to garbage — "
        "cluster/size fields remain reliable), a `Qt\\` plugin/qml tree, and a "
        "resource subtree (maps/speech/sms). **All 31 EXEs are native "
        "(WinCE/ARMv7, `C:\\SPAIHU\\M-CPU\\…` build lineage)**; the Qt side is "
        "one binary (`QtArbiter.exe`) hosting Qt 5.1 tile apps. Import counts "
        "omit `COREDLL`/CRT plumbing (except for binaries that import nothing "
        "else); `IPI IF` lists the `IPI_<domain>ExtIF` interfaces the binary "
        "binds — i.e. which bus domains it owns or consumes.\n")
    out.append(MYSTERY.rstrip() + "\n")
    out.append(MANIFEST.rstrip() + "\n")

    for title, kind in (("Executables", "exe"), ("OEM and support DLLs", "dll")):
        sel = [r for r in rows if r["is_dll"] == (kind == "dll")]
        sel.sort(key=lambda r: r["name"].lower())
        out.append("## %s\n" % title)
        out.append("| Binary | sha256-12 | Key imports (dll:count) | IPI IF | Role | Conf. |")
        out.append("|---|---|---|---|---|---|")
        for r in sel:
            role, conf = ROLES.get(r["name"], ("*unclassified*", "?"))
            dom = ", ".join(" `%s`" % d for d in sorted(r["domains"])[:4]) or "—"
            if len(r["domains"]) > 4:
                dom += ", +%d" % (len(r["domains"]) - 4)
            out.append("| `%s` | `%s` | %s | %s | %s | %s |" %
                       (r["name"], r["sha"][:12], fmt_imports(r["imports"]),
                        dom, role, conf))
        out.append("")

    out.append("## Third-party runtimes present in APL (catalogued, not carved)\n")
    out.append("| Set | Role |")
    out.append("|---|---|")
    for name, role in THIRD_PARTY:
        out.append("| %s | %s |" % (name, role))
    out.append("")
    out.append("Confidence: **high** = PDB/source path or self-describing "
               "strings; **medium** = behaviour inferred from imports/strings; "
               "unclassified rows need analysis. Regeneration picks up added "
               "carves automatically — classify them here in `ROLES`.")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("apl", help="carve dir (fatout/apl)")
    ap.add_argument("--fatout", default=None, help="earlier carve dir (fatout)")
    ap.add_argument("--configs", default=None, help="config carve dir")
    ap.add_argument("--out", default="docs/modules/apl-imports.md")
    a = ap.parse_args()
    dirs = [a.apl] + ([a.fatout] if a.fatout else [])
    seen, rows = set(), []
    for d in dirs:
        for n in sorted(os.listdir(d)):
            if not n.lower().endswith((".exe", ".dll")) or n in seen:
                continue
            seen.add(n)
            r = scan(os.path.join(d, n))
            r["name"] = n
            r["is_dll"] = n.lower().endswith(".dll")
            rows.append(r)
    page = render(rows, a.apl, a.fatout, a.configs)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w", encoding="utf-8", newline="\n").write(page)
    print("wrote %s (%d binaries)" % (a.out, len(rows)))


if __name__ == "__main__":
    sys.exit(main())
