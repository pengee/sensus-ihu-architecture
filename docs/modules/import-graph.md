# Import graph — bus DLLs

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/importgraph.py` (`generated 2026-12-29T00:19:57Z`). 
    Inputs: local `inventory/inventory.json` + `fatout/` carves (paths via `--inventory` / `--fatout`).

Evidence base: IHU 3.2 RAMIMAGE module import tables (407 modules) and the two
`\SD2\APL` FAT-partition carves (`QtVictoriaIF.dll`, `IVIExtension.dll`, pefile).
Match is case-insensitive on the PE import-directory DLL names; a module that
loads a target only via `LoadLibrary` will **not** appear.

## Matrix

| Target | RAMIMAGE importers | SWDL bank | SWDL importers |
|---|---:|---|---:|
| `IPILib.dll` | 6 | present | 5 |
| `NEventBaseLib.dll` | 13 | present | 8 |
| `NStandardLib.dll` | 40 | present | 19 |
| `SharedMem.dll` | 1 | present | 1 |
| `shm.dll` | 0 | present | 0 |
| `iccom_if.dll` | 1 | present | 1 |
| `UICommonLib.dll` | 3 | present | 3 |
| `AppSettingLib.dll` | 7 | present | 3 |
| `EBLib.dll` | 4 | present | 3 |
| `NEventWatcher.exe` | 0 | present | 0 |

## RAMIMAGE importers per target

### `IPILib.dll`

imported by: 6 modules — `CamEvRecv.exe`, `CPManager.dll`, `HMIManager.exe`, `Navi_Main.dll`, `UICommonLib.dll`, `VehicleFunction.exe`

SWDL bank: present; imported by 5 SWDL modules.
  RAMIMAGE-only importers: `CamEvRecv.exe`, `Navi_Main.dll`, `VehicleFunction.exe`
  SWDL-only importers: `Diag.exe`, `UGW.exe`

### `NEventBaseLib.dll`

imported by: 13 modules — `CamEvRecv.exe`, `GestureLib.dll`, `HMIFacadeLib.dll`, `HMIManager.exe`, `IPILib.dll`, `Navi_Main.dll`, `NDeviceLib.dll`, `NEventWatcher.exe`, `NStorageLib.dll`, `RNCommLib.dll`, `RNLogGeneratorLib.dll`, `UICommonLib.dll`, `VehicleFunction.exe`

SWDL bank: present; imported by 8 SWDL modules.
  RAMIMAGE-only importers: `CamEvRecv.exe`, `GestureLib.dll`, `HMIFacadeLib.dll`, `Navi_Main.dll`, `RNCommLib.dll`, `RNLogGeneratorLib.dll`, `VehicleFunction.exe`
  SWDL-only importers: `Diag.exe`, `UGW.exe`

### `NStandardLib.dll`

imported by: 40 modules — `AppLanguageLib.dll`, `AppLoader.exe`, `AppProfileLib.dll`, `AppSettingLib.dll`, `AuditLogLib.dll`, `CamEvRecv.exe`, `CPManager.dll`, `DlnaLib.dll`, `EBLib.dll`, `eMMCMntErr.dll`, `FontEngine.dll`, `FontLib.dll`, `GestureLib.dll`, `GraphicsLib.dll`, `HMI_TTSUtility.dll`, `HMIFacadeLib.dll`, `HMIManager.exe`, `IPILib.dll`, `Navi.exe`, `Navi_Main.dll`, `NDeviceLib.dll`, `NEventBaseLib.dll`, `NEventWatcher.exe`, `NStorageLib.dll`, `Phonetizer.dll`, `QtXMLConfig.dll`, `RNCommLib.dll`, `RNLogGeneratorLib.dll`, `SecureFileManagerLib.dll`, `SPCacheLib.dll`, `SPCoreLib.dll`, `Startup.exe`, `StartupLib.dll`, `StreamCacheLib.dll`, `StreamCoreLib.dll`, `StreamProtocolLib.dll`, `SubTitleDecoder.dll`, `UICommonLib.dll`, `VehicleFunction.exe`, `WSCF.dll`

SWDL bank: present; imported by 19 SWDL modules.
  RAMIMAGE-only importers: `AppLanguageLib.dll`, `AppLoader.exe`, `AppProfileLib.dll`, `CamEvRecv.exe`, `DlnaLib.dll`, `eMMCMntErr.dll`, `HMI_TTSUtility.dll`, `HMIFacadeLib.dll`, `Navi.exe`, `Navi_Main.dll`, `Phonetizer.dll`, `QtXMLConfig.dll`, `RNCommLib.dll`, `RNLogGeneratorLib.dll`, `SecureFileManagerLib.dll`, `SPCacheLib.dll`, `SPCoreLib.dll`, `StartupLib.dll`, `StreamCacheLib.dll`, `StreamCoreLib.dll`, `StreamProtocolLib.dll`, `SubTitleDecoder.dll`, `VehicleFunction.exe`, `WSCF.dll`
  SWDL-only importers: `Diag.exe`, `InstallDataValidationLib.dll`, `UGW.exe`

### `SharedMem.dll`

imported by: 1 modules — `shm.dll`

SWDL bank: present; imported by 1 SWDL modules.

### `shm.dll`

imported by: 0 modules — _none_

SWDL bank: present; imported by 0 SWDL modules.

### `iccom_if.dll`

imported by: 1 modules — `shm.dll`

SWDL bank: present; imported by 1 SWDL modules.

### `UICommonLib.dll`

imported by: 3 modules — `HMIManager.exe`, `Navi_Main.dll`, `VehicleFunction.exe`

SWDL bank: present; imported by 3 SWDL modules.
  RAMIMAGE-only importers: `Navi_Main.dll`, `VehicleFunction.exe`
  SWDL-only importers: `Diag.exe`, `UGW.exe`

### `AppSettingLib.dll`

imported by: 7 modules — `AuditLogLib.dll`, `CamEvRecv.exe`, `HMIFacadeLib.dll`, `HMIManager.exe`, `Navi_Main.dll`, `Phonetizer.dll`, `VehicleFunction.exe`

SWDL bank: present; imported by 3 SWDL modules.
  RAMIMAGE-only importers: `CamEvRecv.exe`, `HMIFacadeLib.dll`, `Navi_Main.dll`, `Phonetizer.dll`, `VehicleFunction.exe`
  SWDL-only importers: `Diag.exe`

### `EBLib.dll`

imported by: 4 modules — `HMIManager.exe`, `Navi_Main.dll`, `UICommonLib.dll`, `VehicleFunction.exe`

SWDL bank: present; imported by 3 SWDL modules.
  RAMIMAGE-only importers: `Navi_Main.dll`, `VehicleFunction.exe`
  SWDL-only importers: `Diag.exe`

### `NEventWatcher.exe`

imported by: 0 modules — _none_

SWDL bank: present; imported by 0 SWDL modules.

## FAT carves (`\SD2\APL`) — how the Qt layer reaches the bus

### `QtVictoriaIF.dll` — 13 imported DLLs

- `AppSettingLib.dll` ← bus target
- `COREDLL.dll`
- `NDeviceLib.dll`
- `NEventBaseLib.dll` ← bus target
- `NStandardLib.dll` ← bus target
- `NStorageLib.dll`
- `NSystemInfoLib.dll`
- `QtGestureLib.dll`
- `QtIPCCommLib.dll`
- `QtUICommonLib.dll`
- `StreamCoreLib.dll`
- `StreamProtocolLib.dll`
- `WININET.dll`

### `IVIExtension.dll` — 4 imported DLLs

- `COREDLL.dll`
- `msvcr90d.dll`
- `Qt5Cored.dll`
- `QtVictoriaIF.dll`

Note: `IVIExtension.dll` reaches the bus only *transitively* through
`QtVictoriaIF.dll`; `QtVictoriaIF.dll` is where the Qt layer touches
`AppSettingLib.dll`, `NEventBaseLib.dll` and the `N*` platform libs directly.
