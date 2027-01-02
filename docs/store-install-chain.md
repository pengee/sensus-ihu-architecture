# Store & install chain on-device

Evidence base: IHU 3.2 dump study, 2026-12-29 — full-image raw sweeps (6 GiB), PE import/export parse of **1,167 binaries** (RAMIMAGE 432, SWDL 332, SWDL2 332, carved APL/fatout 65, dedicated W7 carves 6), plus targeted ASCII + UTF-16LE string analysis. **Status: chain traced; signature verdict proven negative for every reachable install path.** Complements [App Platform](app-platform.md) (channels), [Boot & OS](boot-os.md#swdl-frames) (frame format), [Diagnostics & Updates](diagnostics-updates.md), [Security](security.md).

## TL;DR

Every install channel — USB stick, SPA cloud OTA, workshop UDS — funnels through **`OTAManager.exe` as the arbiter** and **`Diag.exe` as the executor** that writes the eMMC. Integrity is **CRC16/CRC32 only**; gatekeeping is **version-compatibility + user consent + UDS security-access keys**. **No cryptographic verification of update payloads exists anywhere reachable in the dump** (details and sweep coverage in §Signature verdict). Crypto capability *is* present on the ROM (ARM CryptoCell lib `CRYS.dll`, `crypt32`/schannel, `libeay32`) but no install-path binary imports or links it.

OTAManager's own state lives on **p1** as `\OTAManager\OTAM.dat` - the per-unit install registry (part number / package ID / display name / icon path per package, plus the purchasable map-region catalog). It accepts **synthetic part numbers**, which is how homebrew installed through the stick/store channels shows up alongside OEM apps - see [Hardware & Storage](hardware-storage.md) [verified on the XC40, 2027-01-02].

## The chain

```mermaid
flowchart TD
    USB["USB stick, one VBF at FAT32 root"] --> MNT["AppLoader.exe: mounts eMMC parts + USB, reads BootAreaInfo via SYS driver"]
    MNT --> START["Startup.exe: launches APL suite from SD2\APL incl Diag, OTAManager, QtArbiter, FIM, UGW"]
    START --> SCAN["Diag.exe / MapUpdate.exe / DTS.exe scan mounted volumes for *.vbf"]
    SCAN -->|"RequestInstallPermission@IPI_OTAManager"| OTA["OTAManager.exe, ExternalInterface + SystemInstallSequence"]
    SPA["SPA cloud services via WSCF.dll + WinINet, MSG_CONFIG.ini ssl=0"] --> OTA
    K2L["UGW.exe K2L gateway over TCP (APL: RequestUds relay only; recovery bank: + TransferData / SecurityUnlock)"] -->|"IPI RequestUds"| DIAG
    OTA -->|"RequestInstallCheck@IPI_HMIManager"| HMI["HMIManager.exe, consent popups incl Gracenote update confirm"]
    HMI -->|"ReplyInstallCheck result"| OTA
    OTA -->|"NotifyInstall@IPI_Diag, folder path"| DIAG["Diag.exe UISwdl_OTA: VBF search + parse + flash"]
    OTA -->|"NotifyInstall@IPI_QtArbiter"| QA["QtArbiter.exe tile install, no integrity check found"]
    OTA -->|"MapUpdateNotifyInstall@IPI_MapUpdate"| MU["MapUpdate.exe navi maps"]
    DIAG -->|"parser: CRC16 blocks + CRC32 file_checksum + SW-compat fields"| VAL["InstallDataValidationLib SwCompatibleCheck: part/version compare only"]
    VAL --> WR["WriteBin_SDMemory to DSK0: / DSK2: — RAMIMAGE_A/B, SWDL, APPIMAGE, SH Core, NAVI, SnapShot"]
    WR --> NOR["SetDownloadBootArea via NSystem SetLoadingInfo, NSYS_LOAD_MOD_SWDL — NOR boot selector"]
    NOR --> NX["Next boot: other bank. Recovery lane: SWDL-bank Startup.exe launches HMIManager + Diag + UGW"]
```

## The installer-arbiter: OTAManager.exe (proven)

`OTAManager.exe` (APL, 424 KB, launched by `Startup.exe` with `OTAManager_StartEvent`) is the single dispatcher for all install lanes — its IPILib imports name every handoff: `NotifyInstall@IPI_Diag(NString&)`, `NotifyInstallCancel@IPI_Diag`, `RequestChangeSide@IPI_Diag` (A/B flip), `NotifyInstall@IPI_QtArbiter(InstallType, InstallInfo)`, `MapUpdateNotifyInstall@IPI_MapUpdate(NString&)`, `RequestInstallCheck@IPI_HMIManager`, plus `OnIPI_OTARequestInstallPermissionEvent` handling, `SystemInstallSequence`/`InstallService` state machines, `_Trash_%08x` staging folders, and `IPI_TELEMNotifyCommand*` (modem) events [analysis: fatout\OTAManager.exe pefile import dump + string table].

Its HTTP transport is `WSCF.dll` (`ControlBase::setUrl/open/sendRequest`, Base64, gzip) on plain **WinINet** — no TLS-specific symbols; per-service `ssl=0|1` comes from `MSG_CONFIG.ini`, and **every service in the shipped config has `ssl=0`** — including `SoftwareManagement`, `AvailableUpdates`, `AvailableAccessories`, `Downloads`, `MapUpdates`, `Login`, `Password` [analysis: APL `/.P!/MSG_CONFIG.ini`, `HTTP_CONFIG.ini` (WinInet web-service framework config, Japanese comments — Fujitsu Ten SPA lineage)]. OTA payload content therefore travels without TLS *and* without any signature to verify after download — channel is the only place a MITM would surface, and it's off by configuration on this unit. (The TLS *capability* for `ssl=1` configs lives elsewhere: `CommManager.exe` holds Schannel client TLS + SPA client-cert provisioning via `spacert.pfx`/`PFXImportCertStore` — [Connectivity §CommManager](connectivity.md#commmanager).)

## The executor + SWDL frame writer: Diag.exe (proven — answers open question 11)

`Diag.exe` (APL, 6.1 MB) contains the complete on-device SWDL writer:

- **Intake**: `UISwdl_OTA::OnIPI_DiagNotifyInstallEvent … [m_FolderPath:%s]` → `VBF File Search Start [SearchPath=…] *.vbf` [analysis: UTF-16 strings ~0x4466d8].
- **Parsing**: an error table enumerating every accepted VBF field — `Number of File`, `File Name`, `File Address`, `File Size`, `CRC32`, `Start Address`, `Submodule Name/Size`, `Strage Location`, `Sw Part Number`, `Sw Version(r)`, `Sw Part Type`, `Sw ZGS`, **`SW compatibility format1/2/3` + `HexConv 1/2/3`**, `file_checksum`, `data_format_identifier (0x00 / 0x10)`, `Format Version` — i.e. exactly the descriptor the community's `deploy-vbf.py` emits [analysis: Diag.exe strings 0x47a498–0x47b468; community: aoihu `updates/vbf-ihu-install.md`, tools/deploy-vbf.py header format]. The 0x10 payload codec is **Okumura LZSS EI=10/EJ=4** — deliberately not re-derived here, see <https://github.com/venraij/aoihu> (`updates/vbf-0x10-codec.md`).
- **Integrity inside the writer**: `ERROR GetCrc16BlockData …`, `ERROR** CXF_SecurityCheck`, `[CXF_SecurityCheck]Aborted the CRC check`, `SECURITY CHECK FILE SIZE=[%d]` — per-block CRC-16-CCITT + CRC32 manifest, nothing else [analysis: Diag.exe 0x446de0–0x4479d0; matches `crc_hqx(0xFFFF)` framing of deploy-vbf.py].
- **Writing**: `RAM Disk Image A DOWNLOAD`, `WriteBin_SDMemory(SH Core / AppImage / SnapShotImage / NAVI / SWDL)`, `NANDMemoryMap NAND_MEM_ITEM_RAMIMAGE_A_SIZE / RAMIMAGE2_A / …_B` range checks, block devices **`DSK0:` / `DSK2:`**, `SwdlFLManager`, `CXF_SwdlModuleSkipCheck`, resume journaling (`[SwdlResume]` progress-file family), and side flip via `[SetDownloadBootArea] SetBootArea Complete::SWDL[%d] OS[%d] APP[%d] SH[%d]` + `NSYS_LOAD_MOD_SWDL` [analysis: Diag.exe strings 0x423abc, 0x444–0x447, 0x475 region].
- Block ownership handshake before writing: `IPI_DiagReplySwdlStartBlockOwnersManualEvent` / `…EndBlockOwnersManualEvent` [analysis: Diag.exe + IPILib exports].

**Recovery bank**: SWDL-bank `Startup.exe` launches `HMIManager.exe`, `Diag.exe`, `UGW.exe` — recovery flashing runs the same executor; the bank's `Diag.exe` (1.4 MB) carries the same `SECURITY.DEF` string and Ethernet TCP threads (`Diag_EtherTcpThread_HU/Serial`) [analysis: out/SWDL/modules strings]. `nk.bin` of the SWDL bank also contains `*.vbf` (XIP image). **`UGW.exe` is the gateway, not a writer** — with a W7 refinement: the three `UGW.exe` copies are *not* equal. The APL build relays `RequestUds`/`NotifyResponseUds` only (**zero** security or transfer commands); the recovery-bank build is the full K2L protocol endpoint (`K2LSegmentation`, `TransferData`, `Security Unlock/Lock`, `InitBlockSequenceCounter`, `SetCompressFlag`, `CloseSDMem`/`WriteSDM`, dummy `TesterPresent`, TCP client to the "edge node") — so the on-device leg of the community "UDS at CAN-ID 0x1201" flash lane rides the **recovery** gateway, and the 0x27 unlock command terminates upstream, not in APL userland [analysis W7: import + string diff across `fatout\apl\UGW.exe` vs `out/SWDL/modules/UGW.exe`; details [modules/Diag.md §UDS lane](modules/Diag.md#uds-lane-answers-oq26); community: aoihu vbf-ihu-install].

## The validation gate: InstallDataValidationLib.dll — version-compat only (proven)

Exports: `StartValidation(int, char**)`, `SwCompatibleCheck()`, `SwCompatibleCheckForOTA()`, `DeleteTrashFile()`, ctor/dtor/assign. Its log strings show exactly what it checks: `SwCompatibleCheckCore - cmp bp/fp [%s/%s]`, `CmptPartNumber`, `PartNumber`, `NorAddr`, `GetBootArea - GetLoadingInfo error`, `BackupKey`, `SwCompatibleCheck - no compatible file` — i.e. it reads the installed boot-area/part-number info and compares against the VBF's embedded SW-compatibility fields. **No hash, no key, no crypto imports** (imports: `NDeviceLib`, `NStorageLib`, `NStandardLib`, `COREDLL` only).

Who actually links it (static imports, entire dump):

| Importer | Functions | Scope |
|---|---|---|
| SWDL/Diag.exe **and** SWDL2/Diag.exe | `SwCompatibleCheck` + ctor/dtor | recovery-side VBF gate |
| APL/OTAManager.exe | ctor/dtor + `DeleteTrashFile` | trash-folder cleanup of staged installs |

`StartValidation` occurs **4 times in the whole 6 GiB image** — 3 = the IDV copies' own export tables (SWDL, SWDL2, APL), 1 = the *method-name string* `ExternalInterface::StartValidation` inside OTAManager.exe (its IPI-facing request name; no import thunk, no `GetProcAddress` anywhere in OTAManager). `SwCompatibleCheckForOTA` occurs **once** in the whole image (the APL IDV export table) — **zero callers**: the OTA-side compat check was never wired up (the SPA backend curates compatible lists server-side instead, consistent with `AvailableUpdates` being a cloud query) [analysis: full-image raw scans of `StartValidation` / `SwCompatibleCheck` / `ForOTA`, pefile import parse of all 1,167 PEs]. **Status: proven.**

Non-crypto gates that *do* exist:

1. **User consent**: `RequestInstallCheck@IPI_HMIManager` → `ReplyInstallCheck(IPI_HMI_INST_CHK_RES)` with the "update confirm" popups (`label_popup_text_gracenote_update_confirm`, `SoftwareUpdates` settings resources) [analysis: OTAManager imports; HMIManager.exe strings].
2. **Diagnostic security access**: `SWDL_SEC_KEY` / `NBP_SWDLKEY_V100`, `GetSwdlKeyInfo … result=%d type=%d key=%s`, `DataManagerNBackupSWDLKey` (Diag.exe strings), K2L `Security Unlock/Lock` (recovery-bank UGW.exe only — W7 diff: neither Diag build nor the APL UGW contains them) — UDS-0x27-class seed/key protecting *who may command* a flash, enforced upstream of APL userland [analysis: Diag.exe + recovery UGW.exe strings; W7 cross-check in [modules/Diag.md](modules/Diag.md)].
3. **Audit trail**: `AuditLogLib.dll` exports `AUL_ResultCertSender`, `AUL_ResultOtaSender`, `AUL_ResultSignSender`, `AUL_NVMAccesser(AUL_CERT_PARAMS)` — certificate/sign/OTA *results are recorded to NVM* (recording, not verification) [analysis: AuditLogLib exports; inferred role].
4. **Version monotonicity** — the community-observed rule that part-number version letters must increase [community: OpenIHU deployment.md; SensusDoom practice]; mechanically this is the compat/part-number comparison above.

## Store lane & Qt tiles (proven / inferred)

- The string `SPAppstore` / `spappstore` **never occurs in the entire image** — there is no store client in ROM. The homebrew store reaches the unit *as a VBF install itself*: a "deployment VBF" whose first block is the text descriptor (`SPA_PPLICATION` marker, `sw_part_type = DATA`, `data_format_identifier = 0x00`, per-file `P=<destination folder>`) — Diag.exe's SWDL machinery copies the app to `\HDD3\Qt\0x<PkgID>\app\` and icons to `\SD\Qt\APPICON`; thereafter the homebrew app's own service self-updates over the network [analysis: literal scan n=0; community: deploy-vbf.py docstring in `ihu-dump-analysis/tools`, madboydwg vbf-usb-pack].
- **QtArbiter performs no package-integrity check**: a full sweep of `QtArbiter.exe` (4.3 MB) for manifest/signature/hash/verify/validation strings returns only process-health machinery (`CheckQtProcessFinished`, memory watchers) — tile installs arrive via `NotifyInstall@IPI_QtArbiter` and are unpacked as trusted content. **This answers open question 16 (QtArbiter package validation rules): there are none** [analysis: fatout\QtArbiter.exe string sweep].
- Native-app launch configuration lives in `NATIVE_MANIFEST.ini` (per-app `applicationName`/`applicationID`, memory-restart thresholds) — the manifest counterpart the APL page was hunting for [analysis: carved `/.P!/NATIVE_MANIFEST.ini`; cross-ref [APL App Suite](apl-partition.md)].
- `AppLoader.exe` (ROM, imports only `NStandardLib`+`COREDLL`) does boot-mount, `BootAreaInfo CheckSum` validation (sum, not hash), per-partition mount, file copy with **read-back compare** (`FileVerify … SrcRet/DstRet` — copy fidelity, not signature), and honors a `KeyFile` on USB writing `APL_LOAD_MODE_ON.dat` (developer load-mode flag file) — no crypto [analysis: AppLoader.exe UTF-16 string dump].

## Signature verdict — proven negative within dump reach

**No install/update path reachable in this dump cryptographically verifies code.** The strongest true statements:

- VBF container and every on-device writer authenticate payloads with **CRC-16-CCITT per block + CRC32 manifest** only (`file_checksum`, `GetCrc16BlockData`, `CXF_SecurityCheck … CRC check`) [analysis, above].
- The strings `Signature` / `'Signature' not found` / `The signature length does not match` in Diag.exe belong to a **workshop "Menu file" parser** (`[DOFLASH]`, `[AUTOMENU]`, `HwSnr`→`SwSnr` tables, `SECURITY.DEF`) — grammar errors for a descriptor supplied by the *same* untrusted source as the flash data; Diag.exe imports no crypto library at all and contains **no MD5/SHA-1/SHA-256 IV constants** [analysis: Diag.exe 0x481c78–0x4828b4; IV-constant scan of 14 chain binaries, zero hits; `SECURITY.DEF` literal also present twice in raw eMMC data regions, file not in any filesystem listing — inferred: workshop-carried].
- ROM *has* real crypto that the install chain simply doesn't use: `CRYS.dll` is the ARM TrustZone CryptoCell library (`CRYS_RSA_Verify`, `CRYS_ECDSA_*`, `CRYS_HASH/HMAC`, `CRYS_AES_*`) — **its only importer in the entire dump is `SecureFileManagerLib.dll`, and only `_DX_AES`** (AES-protected NVM store `UBIQ_SF_write_data/read_data/confirm_data` with its own `VALID HASH!!!` integrity complaint; FIM.exe imports the UBIQ SFM for its encrypted data). OpenSSL `libeay32/ssleay32` ships in APL but is imported only by `AndroidAuto.exe`/`AndroidAutoAdapter.dll`. `crypt32` importers are TLS infrastructure (`schannel`, `wininet`) plus `CommManager.exe` (client-cert provisioning, `PFXImportCertStore`) and `Navi_Main.dll` (`CertOpenStore` — map **copy-protection/DRM**, tie-in `IPI_MapUpdateFIMCopyProtectionEvent`, inferred) [analysis: whoimports pass over all roots + pexports of CRYS/SecureFileManagerLib].
- PKCS#7 certificate bundles (`autopriv.p7b`, `autospc.p7b`, `ciroots.p7b`, `sysroots.p7b`, `syscas.p7b`) ship in ROM and back WinINet/schannel — usable for HTTPS server auth only where a service config sets `ssl=1`, which none of the OTA services do (§arbiter).
- **Excluded from the verdict** (unchanged from [Security](security.md)): first-stage / secure-boot state — not in capture; nothing in this study says the boot chain itself verifies nothing, only that **from the running OS down, nothing gates what gets flashed**.

**Sweep coverage for the negative**: 1,167 PEs parsed for imports/exports (RAMIMAGE modules+files, SWDL, SWDL2, all carved APL binaries in `fatout` incl. `fatout/apl`, W7 carves); string sweeps (ASCII + UTF-16LE) for `VBF|Gracenote`, `\.vbf`, `InstallDataValidation`, `signature|rsa|authenticode|cert|crypt`, `security|sec_key|skipcheck`, manifest/verify/hash patterns across all trees; whole-image 6 GiB raw scans for `InstallDataValidation` (75), `StartValidation` (4), `SwCompatibleCheck` (25), `ForOTA` (1), `SECURITY.DEF` (4), `SPAppstore`/`spappstore` (**0**), `Gracenote` (137 — all media-DB UI/SDK, e.g. `gnsdk_*`); SHA/MD5/SHA-256 IV-constant scan across the 14 chain binaries.

## Corrections forced by this pass

- **FIM.exe is not a "firmware/install manager"** (the [APL page](apl-partition.md) guess): it is the **service-backend/telematics hub interface** — `FIM_CmdClient`/`FIM_HubClient` TCP clients, SubCpu protocol service, `FIMSendChart` uploads (`CodeFingerPrint`, `SWVersion`, `DtcInfo`, `SwdlKeyInfo`, subscription info), `ServiceHistoryRead/WriteIHUFIM@IPI_Diag`, encrypted writes via `UI_ServiceEncryptWrite` + UBIQ `SecureFileManagerLib`, and FileCleaner trash-move logic; it loads a third-party adapter `%s\FIM.DLL` (part `62906102.FIM`) [analysis: w7_install\FIM.exe string sweep]. It therefore never was a signature-check candidate.
- `diagnostics-updates.md` OQ "who writes SWDL frames on-device" → **Diag.exe** (both banks), §executor.

## Open questions

1. `SECURITY.DEF` / DOFLASH menu-file semantics: **grammar extracted 2026-12-29 (W7)** — sections `[UPDATE]/[DOFLASH]/[AUTOMENU]/[VEBJOBS]`, `HwSnrZgs`/`SwSnrZgs` wildcard entries, `Signature`/`CRC`/`SIZE`/`Path-name` attributes; HU-side checks = **presence + length only**, payload integrity = CRC — nothing on-device cryptographically verifies the Signature ([Diag.md §menu-file parser](modules/Diag.md#menu-file-parser-closes-oq1-as-far-as-static-allows)). Residual: which workshop tool ships the files + the `[AUTOMENU]` trigger [runtime capture during a VIDA/workshop session; files still absent from filesystems, literal present in two raw data regions].
2. UDS 0x27 seed/key algorithm for the `NBP_SWDLKEY_V100` key kind (bench experiment; do not publish keys).
3. `IPI_DataServerReplyInstallPermission{OTAManager,MapUpdate}Event` — no responder found in the carved set; DataServer domain owner unidentified.
4. `MSG_CONFIG.ini ssl=0` on `Login`/`Password` — verify at runtime whether a proxy/`accessType` preconfig forces TLS in practice [runtime].
5. `KeyFile` → `APL_LOAD_MODE_ON.dat`: exact trigger set for APL load mode (dev-mode) and whether it relaxes anything beyond path selection [IDA pass on AppLoader once worker pool frees].
