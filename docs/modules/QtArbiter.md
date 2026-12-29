# Module dossier: `QtArbiter.exe` (app lifecycle + memory arbiter, `\SD2\APL`)

**Status:** analyzed (IDA deep pass 2026-12-29, W4)
**Buckets:** app-platform — **Present in:** `\SD2\APL` (FAT p3)
**Evidence base:** carved binary (4,329,472 B, sha256 `f86806c0…`, local `ihu-dump-analysis/fatout/QtArbiter.exe`); IDA/Hex-Rays 2026-12-29; OEM PDB under `C:\SPAIHU\M-CPU\…`. Community behavior baseline: OpenIHU `qt-apps.md`.

## Role

The process that owns every Qt app's life: install of app packages, activation/deactivation arbitration, and **memory-pressure termination policy** — the "arbiter" is literal. Central IPI participant: 794 `IPILib` imports (+ NDeviceLib 291, NStandardLib 120, NStorageLib 54, NEventBaseLib 28, `toolhelp.dll` for process enumeration) [analysis: import table].

## Package lifecycle (phase state machine) [analysis: `QtArbiterPackageManagerPhase_*` vftables]

Packages are ZIPs staged in **`\HDD7\apl`** (siblings: `.zip` in, `.del` processed-marker); installed trees go to the app partition (`app`/`data` split; shared area `\HDD3\Qt\SharedData`). Each package is a DWORD **`pkgid`** with an attached per-app config database (`QtXMLConfig::AttachDatabase/ConfigurationExists/GetDatabaseCount`).

| Flow | Phase sequence (verbatim class names) |
|---|---|
| **Install** | `CheckHDDSize` → `ReadManifestFile` → `CreateFolder` → `CopyFile` → `RenameFromTmpFolder` → `SetRollBackForbid`* → `DeleteUnZipFolder` → `NotifyInstallEnd` |
| **Update** | `CheckHDDSize` → `ReadManifestFile` → `StopServiceProcess` → `CreateFolder` → `CopyDataFile` → `CopyFile` → `RenameToTmpFolder` → `RenameFromTmpFolder` → `SetRollBackForbid`* → `DeleteUnZipFolder` → `DeleteRenameFolder` → `NotifyInstallEnd` |
| **Uninstall** | `StopServiceProcess` → `RenameToTmpFolder` → `SetRollBackForbid`* → `DeleteFile` → `DeleteRenameFolder` → `NotifyInstallEnd` → `DeleteDelFile` |

(*conditional.) Package copy walks the tree recursively and **requires exactly one `ManifestFile.ini`** in it [analysis: `sub_19F3F8`].

## ManifestFile.ini schema [analysis: string block, image RVAs `0x26FD38–0x26FF98`]

`FormatVersion` · `PackageID` · `PartNumber` · `QtVersionRequirement` · `TileTemplate` · `ApplicationCategory` · `ApplicationName` (+ `ApplicationName<LANGUAGE>` for ~40 locales + `ApplicationNameTTS`) · `ApplicationVersion` · `AudioOutputPriority` · `UseApplicationMemory` · `IconPath`/`IconPathOTA`/`IconPathMinimized` (`.png`) · `ServiceProcessName%d`/`ServicePriorityLevel%d` (indexed background services) · `ViewProcessName` (UI process) · `SnapshotLogLevel` · `InternetNavi`.

## There is NO code-signature verification of app packages {#no-signature-check}

Proven negative on the binary [analysis]: (a) none of the install/update/uninstall phase sequences contains a validation phase; (b) a whole-image crypto sweep (`signature|verify|crypto|cert|digest|sha1|md5|authentic|licen`) returns only **two** unrelated wide strings — a TLS settings accessor (`url/certificate/issuer/period`) and a **vehicle**-certification data struct (`certificationMethod/autoCertify…` — Volvo car enrollment, not code); (c) QtArbiter does not import or link any crypto provider. The only compatibility gates are *declared* ones: `FormatVersion`, `QtVersionRequirement`, `ApplicationVersion` (+ the separate `InstallDataValidationLib` `SwCompatibleCheck*` used on the OTA side — **not linked by QtArbiter**; callers now identified: SWDL-side `Diag.exe` + OTAManager cleanup only, see [store & install chain](../store-install-chain.md#the-validation-gate-installdatavalidationlibdll-version-compat-only-proven)). This matches field reality: unsigned community VBF packages install and run.

## Arbitration (why one app yields to another)

Adjacent to the manifest block sits the memory-monitor policy — `MemMonitorTime`, `NormalTimeout`, `RequestFreeTimeout`, `RequestTermTimeout`, `ForceTermTimeout`, `RequestTermPercent`, `ForceTermPercent` [analysis: same string block]: a graduated pressure ladder — wait → ask apps to free memory → request termination → force termination, with per-app budgets via `UseApplicationMemory`. Cooperative members implement the handshake QtArbiter drives through IPI: `IPI_RequestStopProcessingEvent` → app → `IPI_UnknownExtIF::NotifyStopProcessingFinEvent` [analysis: imports]. Process health via `NProcSanityEvent` + `NotifyProcessAbend` + `toolhelp` sweeps. Launch goes through `NProcessManager` (NEventBaseLib, [dossier](NEventBaseLib.md)) — no direct `CreateProcess` import [analysis].

## Homebrew notes

- Our store/VBF pipeline already rides this machinery (SensNES/SensNES9X live) — this dossier documents **every manifest key the arbiter reads**, so manifests can be authored precisely: notably `AudioOutputPriority` (audio arbitration — relevant to emulator sound) and `UseApplicationMemory` (how aggressively your app gets reaped).
- Long-running apps should answer the stop-processing handshake (cooperative exit) to avoid `ForceTermTimeout` kills mid-note.
- No signature gate means community package tooling can produce valid packages entirely offline — the gate is format + version declarations.

## Open questions

1. `\HDD7` vs `\SD2` drive-letter mapping (NStorageLib `NDEV` enum, not a hive mount table) — confirm APL == `\HDD7\apl`.
2. `QtXMLConfig` per-pkg DB: file location + format (likely `\HDD3\Qt` area).
3. **RESOLVED 2026-12-29:** callers of `InstallDataValidationLib` = `Diag.exe` (SWDL/SWDL2 banks, `SwCompatibleCheck` gate) + `OTAManager.exe` (`DeleteTrashFile` only); `StartValidation`/`SwCompatibleCheckForOTA` have **zero callers** image-wide → [store & install chain](../store-install-chain.md).
4. `__QtADBEntryImageFolder__`: ADB.exe's role in app tile images — ADB is now identified as the **Address-Book Database** service ([import map](apl-imports.md)), so this export name is a QtArbiter-side oddity, re-examine with the per-pkg `QtXMLConfig` DB question.

## Evidence log

- 2026-12-29 — IDA deep pass: phase machine, manifest schema, no-signature proof, arbitration ladder, IPI handshake.
