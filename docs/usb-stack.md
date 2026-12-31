# USB stack — controllers, role switch, class drivers, mounts

Evidence base: IHU 3.2 dump study, 2026-12-29 (wave W6) — ASCII/UTF-16LE byte sweeps + import censuses (pefile) of the ROM modules `ehci.dll` (`efc89f0b6ec9`), `ohci2.dll` (`eed64e461841`), `usbd.dll` (`dbb416b8da6e`), `usbhub.dll` (`1e5403119a40`), `USBHostFuncSw.dll` (`4df86d02a071`), `usbehid.dll` (`509884162401`), `ufnex.dll` (`3aa062f816b5`), `ufnipod.dll` (`e1a3cfbc64b2`), `ufncdcncm.dll` (`82013bda11f0`), `usbdisk6.dll` (`acebffa1aac7`), `usbmsc.dll` (`923db46e59b7`), `wavedev_usbaudio.dll` (`a0558e5076cd`), `ODPClass.dll` (`ef9a5efd2f0d`), `flexconnect.dll` (`6f1bd4840d51`), `hsehet.dll` (`2b403bd4666b`), `UsbDummyClient.dll` (`fb097270814d`), `BTCENDIS.dll` (`24a7a917e2a5`), `iPodAtcWrapper.dll` (`62ad3202877a`), `AppLoader.exe` (`aea301bed313`), `LGD.dll` (`5f689ebc511a`), plus structural cell decode of the `SYSTEM\StorageManager` tree in `default.hv` and the local driver-registry machine table (generated [driver registry](modules/driver-registry.md)). Field anchors: USB-stick deployment practice on the real car [field: 2026-12]. Complements [USB networking](connectivity.md#usb-networking) (which network drivers, gadget provisioning — this page answers *how the port flips*), the [NEventWatcher report](modules/NEventWatcher.md) (`NUsb*`/`NHDD*` events, `IPD1:`/`FIP1:`), and the [AndroidAuto report](modules/AndroidAuto.md) (`AOA1:`). **Status: driver graph and role-switch chain traced and byte-verified; runtime activation marked.**

## TL;DR

- **Three USB channels, EHCI + OHCI companion each**: `RSMLD\ClientDrivers\Class\EHCI{,1,2}` (`ehci.dll`, `Index=2/4/6`, `Order=21`) and `OHCI{,1,2}` (`ohci2.dll`, `Index=1/3/5`, `Order=22`) on register pairs `0xEE080000/EE081000`, `0xEE0A0000/EE0A1000`, `0xEE0C0000/EE0C1000` — 3× USB2.0 (high+full/low) on the R-Car H2 [analysis: machine table].
- **Host↔function role switch is a software feature, not USB-OTG**: a dedicated switch driver `USBHostFuncSw.dll` (`RSMLD\ClientDrivers\Class\HFS1`, device `URS1:`) exposes `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION/_TO_HOST` and drives the switch by mapping GPIO + EHCI register space directly (log strings; I2C/ADC/SPI device mutexes taken around it). There is **no OTG/ID-pin automation** in `ehci.dll`/`ohci2.dll`/`usbd.dll` (proven negative) [analysis].
- **The production callers that open `URS1:` are exactly two**: the Apple host class driver `usbehid.dll` (`iPod_RoleSwitch`, gated by `IOCTL_USB_CARPLAY_SUPPORTED_INFO`) and the gadget function driver `ufnipod.dll` — i.e. **the port flips to function mode for CarPlay/iPhone accessory sessions**; the `NCM` gadget itself contains no role-switch code and rides whatever mode the port is in [analysis]. This resolves the static half of W5's function-mode question (OQ21).
- **Generic HID is absent — no USB gamepad lane**: `usbehid.dll` despite its name is the Mitsubishi *iPod accessory* driver (BSP path `…\volvo_spa_plus\src\drivers\usb\class\usbehid\…`), registered only for Apple devices; no HID user stack (`hidusd`/`HidD_*`), no joystick driver, no raw input anywhere in the bank (all 0×). A class-3 (HID) device matches no client and falls through to the catch-all `UsbDummyClient.dll` [analysis; §HID verdict]. **The client table is registry data and writable at runtime — the community gamepad driver takes exactly that route (§Gamepad lane).**
- **Storage is fully OEM-curated**: mass storage (`USBDISK6.DLL`+`usbmsc.dll`) mounts sticks under the **`\UH*`** roots (profile `Folder=UH` in `SYSTEM\StorageManager\Profiles\USBHDProfile`, FATFS subkey sets `DisableFormat=1`); **zero `Autorun`/`autorun` hits anywhere** — nothing on a stick executes itself [analysis + field].
- Overcurrent and per-port Vbus live in two layers: HCD hub threads (`over current!`/`Recovery over current!`, both HCDs) and `HFS1` (`Vbus on/off`, `PortReset assert/negate`, `OVCSleepTime`); the app-facing `NUsbOverCurrentEvent` is a [NEventWatcher](modules/NEventWatcher.md) event class [analysis].

## Map

```mermaid
flowchart LR
    subgraph HW["R-Car H2 USB"]
        CH0["channel 0-2<br/>EHCI (HCD 2/4/6)<br/>+ OHCI (HCD 1/3/5)"]
        SW["port switch HW<br/>GPIO + I2C (inferred)"]
        SMSC["SMSC-class device<br/>0x0424:0x2510 (flexconnect)"]
    end
    subgraph K["M-CPU kernel"]
        USBD["usbd.dll<br/>LoadClients / ClientDrivers / ConnectStatus"]
        HFSW["USBHostFuncSw.dll → URS1:<br/>SWITCH_CONTROLLER_TO_{FUNCTION,HOST}<br/>Vbus / BCharging / PortReset threads"]
        UFN["ufnex.dll (UFN1:)<br/>gadget core, enumerates<br/>Drivers\\USB\\FunctionDrivers"]
        CL["class clients: usbhub UHB · USBDISK6 DSK ·<br/>UsbEHid HID(Apple) · usbecm/usbncm ·<br/>usbacm_rndis RND · wavedev_usbaudio WAV ·<br/>ODPClass ODP · hsehet JIG · UsbDummyClient DUM"]
        FN["functions: ufnipod.dll FIP1:<br/>ufncdcncm.dll FNCM1: (FNCMVA1)"]
    end
    subgraph U["user mode"]
        NEW["NEventWatcher<br/>NUsb{Basic,Storage,Modem}Handler · NUsbOverCurrentEvent · mount monitor"]
        FS["apps · LGD logs · wavedevHF · Navi_Main<br/>read/write \UH10..\UH90 roots"]
    end
    CH0 --- USBD --- CL
    CH0 <-.-> SW
    HFSW -->|role flip| CH0
    usbehid["UsbEHid iPod lane"] -->|CreateFile URS1:| HFSW
    FN -->|CreateFile URS1:/UFN1:| HFSW
    UFN --- FN
    SMSC -.->|URS2: (2nd URS driver)| CL
    USBD -->|ConnectStatus / hub events| NEW --> FS
```

## Controller layer

Machine-table rows (values verified in the local table) [analysis]:

| Key | DLL | Index | RegBase | Other |
|---|---|---:|---|---|
| `RSMLD\ClientDrivers\Class\EHCI` | `ehci.dll` | 2 | `0xEE081000` | `HcdCapability=256`, `EnSoftRetry=1`, `IntThreshCtrl=1`, `TotalMemSize=327680` |
| `EHCI1` | `ehci.dll` | 4 | `0xEE0A1000` | ditto |
| `EHCI2` | `ehci.dll` | 6 | `0xEE0C1000` | ditto |
| `OHCI{,1,2}` | `ohci2.dll` | 1/3/5 | `0xEE080000`/`EE0A0000`/`EE0C0000` | `TotalMemSize=131072` |

All six share `Prefix=HCD` with `Order=21` (EHCI) / `Order=22` (OHCI) — classic companion pairing; step between channels is `0x20000`. Both HCDs are the WEC7 Renesas/Mitsubishi BSP builds (`c:\wince700\platform\volvo_spa_plus\src\drivers\usb\hcd\usb20\usb2com\cphysmem.cpp` — 1× UTF-16 in `ehci.dll`), logging cyclically to `DRV_HCD.LOG` / `DRV_OHCD.LOG` (1× each) through `LGD1:` [analysis]. Attach/detach state lands in `Drivers\USB\ConnectStatus` (1× UTF-16 in each HCD; read by `NEventWatcher.exe`, 1×) — that key is how the platform watches plugs [analysis]. `usbd.dll` is stock-shaped (imports only `COREDLL`/`CEDDK`; strings `LoadClients`, `ClientDrivers`, `Drivers\USB` 1×/1×/3× UTF-16) **except** for one custom table: the literal DLL names `S3ctlDrv.dll` (1×), `VspmIF.dll` (2×), `aoap.dll` (1×) sit in its data section (ASCII, one block ~`0x91c8`) — the device manager has baked-in hooks for the S3 controller, the VSP interface and the Android-Accessory lane [proven strings; purpose inferred].

**Refinement of the W5 claim**: `HsUsbFnInterruptEvent` (1× UTF-16 in `ehci.dll`, at the registry-parameter string block next to `EnSoftRetry`/`USBHwRev`/`USBHwID`) is an **optional registry value name** the EHCI driver reads to get a named event — and no hive (`default.hv`, `boot.hv`, `user.hv`) sets it (0× bank-wide outside the DLL). Factory role switching therefore does **not** run through that event; it runs through the URS driver below [analysis].

## Role switch: `URS1:` (`USBHostFuncSw.dll`)

`RSMLD\ClientDrivers\Class\HFS1` loads `USBHostFuncSw.dll` (`Prefix=URS`, `Index=1` → device `URS1:`, `Order=16`, `SupportTopologyAddress=02&01`, `OVCSleepTime=300000`, thread-priority values for USB-Battery-Charging and Vbus-reset threads) [machine table]. Its IOCtl surface (string counts, UTF-16): `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION` (9×), `_TO_HOST` (1×), `IOCTL_URS_CURRENT_CONTROLLER_MODE` (1×), `IOCTL_URS_IS_SWITCHABLE_PORT` (1×); internals `IsSwitchablePort` (1×), `UsbSwitchToFuncController` (5×), `SwapHubPort` (1×), `SetFuncRegister` (2×), `InitUSBHFSRegs` (1×), cyclic log `DRV_HFSW.LOG` (1×), version stamp `Common-04.03-00.00` (1×) [analysis]. Failure/success logs prove the mechanism: `"Failed to VirtualCopy to GPIO space"`, `"...to EHCI registers space"` (GPIO 2×, EHCI 1×), `"Vbus on."` / `"Vbus off."` (1× each), `"PortReset assert Detected."` (1×) — the driver pokes the SoC + board-level switch directly; it also takes `Mutex_NC_I2C_CH0..3`, `Mutex_NC_Adc(if)`, `Mutex_NC_SPI` device mutexes (1× each, `0x52c8+`), so a port mux/PMIC sits on I2C [proven strings; circuit inferred].

**Who triggers the flip (production consumers of `URS1:`, UTF-16, 1× each — bank-wide exhaustive sweep):**

1. `usbehid.dll` — `iPod_RoleSwitch` (1×) + `iPod_GetSupported_Capabilities` (7×) paths: opens `URS1:`, checks `IsSwitchablePort`, sends OK-Port then Role-Switch commands; explicit Apple gate `IOCTL_USB_CARPLAY_SUPPORTED_INFO` (2×) queried through this same driver. Log `"…target port can not Role Switch!!!"` (2×). **Verdict: an attached CarPlay-capable iPhone is the production trigger for function mode** [analysis; exact CarPlay handshake order inferred].
2. `ufnipod.dll` — the iPod function driver itself: `"Role Switch Driver"` (2×) + `"FunctionControl Driver"` opens `URS1:` (1×) and `UFN1:` (1×), sets the gadget serial (`SetSerialNumber`, 1× → registry-provisioned, value not quoted here).
3. Everything else: no consumer found (proven negative by `URS1:`/`IOCTL_URS_*` string sweep across modules + hives). The `NCM` gadget `ufncdcncm.dll` has **zero** role-switch code — the wired-NIC latch from [USB networking](connectivity.md#usb-networking) only becomes visible once something else flips the port (see [open questions](#open-questions)).

`hsehet.dll` (registry `USB\ClientDrivers\hsehet`, `Prefix=JIG`) exports `JIG_Init` etc. (ASCII) and carries the port-path template `HCD%d:` + `%02x&%02x-%02x…` (1× UTF-16 each) — the same topology addressing language as `SupportTopologyAddress`; it has no `LoadClients` match row, so activation is presumably runtime/jig-driven. A factory/service **jig** client [analysis; production trigger role inferred]. A *second* `URS`-prefix driver exists: `flexconnect.dll` (`USB\ClientDrivers\flexconnect`, `Index=2` → `URS2:`) exports the same `URS_Init/Open/IOControl/Close/Deinit` set and binds specifically to `0x0424:0x2510` (SMSC/Microchip VID) via `USB\LoadClients\1060_9520\0\255\flexconnect` — inferred: vendor role/hub companion for an SMSC-class device on one console port [analysis].

## Host class inventory

Full `USB\ClientDrivers` set from the machine table, all DLLs confirmed present in the module bank [analysis]:

| Class key | DLL → Prefix | Match | Reading |
|---|---|---|---|
| `usbhub` | `usbhub.dll` → `UHB` | class 9 (`LoadClients\Default\9\Default`) | standard hub driver (logs hub test mode 1×) |
| `Mass_Storage_Class\6` | `USBDISK6.DLL` (+`usbmsc.dll`) → `DSK` | protocol 6 (SCSI transparent) | sticks/HDDs; `USBHDProfile`/`USBCDProfile`/`USB Disk` strings 1× each |
| `Audio_Class` | `UsbEHid.dll` → `HID` | **VID 1452 = 0x05AC (Apple)**, `bConfigurationValue=2` | *not* audio-class-generic — see §HID verdict / iPod lane |
| `ExtAudio_Class` | `wavedev_usbaudio.dll` → `WAV` | class 1 (`LoadClientsExt\Default\Default\1`) | real USB-audio class → wave device |
| `USBECM_CLASS` / `USBNCM_CLASS` | `usbecm.DLL` / `usbncm.DLL` → `ECM`/`NCM` | `2_6` / `2_13` (CDC) | host networking, [§USB networking](connectivity.md#usb-networking) |
| `usbacm_rndis` | `usbacm_rndis.dll` → `RND` | `2_2_255` + `224_1_3` (RNDIS) | phone tethering lane |
| `Aoap_Class` | `aoap_class.dll` → `ACL` | AOAP | Android accessory — [AndroidAuto report](modules/AndroidAuto.md) |
| `Dsrc_Class` | `dcl.dll` → `DCL` | vendor | DSRC (V2X) device lane |
| `ODPClass` | `ODPClass.dll` → `ODP` | `1747_24592` = `0x06D3:0x6010` (Mitsubishi Electric VID) | bulk-pipe vendor driver, self-describes `"USB ODP Class driver (1.0.1.1)"` (1× ASCII), exports `VUC_Open/DataSend/DataReceive/GetStatus/Reset/Cancel` — companion interface device; identity open (see below) |
| `TUSB3410` | `tfw.dll` → `TFW` | TI TUSB3410 USB↔UART | factory/service serial lane |
| `hsehet` | `hsehet.dll` → `JIG` | no match row (jig flow) | factory/service jig |
| `Dummy` / `LoadClients\Default\Default\Default` | `UsbDummyClient.dll` → `DUM` | **catch-all** | unmatched devices attach here silently |

**Function drivers** are exactly two keys: `USB\FunctionDrivers\NCM` (`ufncdcncm.dll`, `FNCM1:`) and `USB\FunctionDrivers\iPod_Class` (`ufnipod.dll`, `FIP1:`, `idVendor=1747` `idProduct=24608` = `0x06D3:0x6020`, `Product='My Volvo Car'`, `Manufacturer='Mitsubishi Electric Corp.'`; a provisioned serial + MAC values exist in the cells — interface noted, values not quoted) [machine table]. The gadget core `ufnex.dll` (`RSMLD\ClientDrivers\Class\UFN`, `Order=2`) is the Microsoft USBFn MDD: registers under `\Drivers\USB\FunctionDrivers` (1× UTF-16), logs `USBFN` (1×), and remarks `"SetFeature (a_alt_hnp_support) indicate this device does not connected to OTG port!!!"` (1×) — OTG features unsupported, consistent with the software-switched design [analysis].

**Proven negatives** (bank-wide sweeps, all encodings, 0× unless noted): `usbcam`, `PictBridge`, `StillImage` — **no USB camera class** (the `UVCSCMN`/`uvcs_cmn.dll` `UVCS Driver`, `Prefix=VCP`, is a register-driven capture block, not a USB class client); `HidD_`, `hidusd`, `Joystick`, raw-input tokens — see next section; `Autorun`/`autorun` — see §storage; `.vbf` (0×; the single `VBF` hit is codec noise in `ve.dll`) — VBF flashing is update-mode/diagnostics territory, [diagnostics & updates](diagnostics-updates.md), not a class driver in this stack. The BT chip is **not** attached through USB: the PAN adapter `BTCENDIS.dll` (`BTCENDIS1`) is an NDIS miniport over `XBT1:` (1× UTF-16) inside the BT stack, `BTPAN` logs 14× [analysis] — cross-link [NEventWatcher report](modules/NEventWatcher.md).

## HID verdict — why there is no gamepad lane

`usbehid.dll` is the trap. Its source paths are `c:\wince700\platform\volvo_spa_plus\src\drivers\usb\class\usbehid\usbehid.c` + `usbehid_client.c` (1× each UTF-16), but everything it *does* is iPod accessory work: `iPod_ReadThread`/`iPod_WriteData` logs, `Device request(Power supply for iPod)` (1×), report caching (`MaxPreservationReportNum`, also a registry value 1×), `IOCTL_USB_READ_DATA`-style report IO, and on-demand loading of `wavedev_usbaudio.dll` via `IOCTL_USB_CLIENT_LOAD` (5×) when an Apple device needs its audio lane. It registers itself under `Drivers\USB\ClientDrivers\Audio_Class` (1×) — and the machine table binds that class key **only to Apple VID 0x05AC** (+ `bConfigurationValue=2`, Apple's accessory config). The registry's own typo `'UsbEHhid.dll'` (1×) suggests the intended dual naming was never completed [analysis].

A generic HID device (gamepad: class 3) has **no client**: no `LoadClients` entry matches class 3, there is no HID host parser bound to class 3, no `hidusd.dll`/`hid.dll` user DLL, no joystick/vkey router (all 0× bank-wide — the platform has no joystick API surface at all, WEC7-style desktop HID absent; `kbdus.dll` exists but has no USB binding in the table). Class-3 attach → catch-all `USB\LoadClients\Default\Default\Default` → `UsbDummyClient.dll` (`DUM_*` no-op exports, ASCII 1× set): the device enumerates, draws hub power, and produces **no input surface** [proven static; exact runtime behavior = one bench test away]. The only HID vocabulary in the system is iAP *accessory HID reports* (`NIPod*HidReport*` classes in NDeviceLib / the [NEventWatcher report](modules/NEventWatcher.md) — iPod remote-control reports, not a gamepad path).

Later-build note (2026-12-31): the same community JP bench's 3.2 images export an iPod **External Accessory session plane** from NDeviceLib that this dump lacks - `NIPodEASession{Data,SendData,Status}Message` + `SendDataParam`, the matching `NIPodEventCallback` virtuals and `NIPodSystemApdh::EASessionSendData`, plus `NIPodIAppInfo::MatchAction` / `SupportsCarPlay` accessors (present on both bench images, ours on neither; our side uniquely keeps `NotInstApliSetting`) - the accessory lane's API surface grew on the market branch the bench follows; name plane only [community bench: daifuku-labs, issue #3] → [IHU Generations §3.2 cross-build drift](ihu-generations.md#32-cross-build-drift-2026-12-31-community-bench-cross-check).

**Homebrew consequence:** a native USB-pad app would have to (a) register its own `USB\LoadClients\VID_PID\…` class key + custom bulk/interrupt client DLL — activation at runtime has precedent (`BT_DUN` `ActivateDevice()` in [NEventWatcher report](modules/NEventWatcher.md#homebrew-notes)) — and (b) parse HID report descriptors itself (no parser DLL exists). Cost is driver-grade — and it has since been paid by the community: see §Gamepad lane below. The phone-as-controller route (PadLink's design) or the BT lane remain the zero-driver alternatives.

## Gamepad lane — the `LoadClients` extension in practice (2026-12-30)

The §HID verdict proved the ROM offers no gamepad class client — but the client table it consults is **plain registry data**, writable at runtime by any installed app, and that is the lane the community took. [AYastrebov/sensus-gamepad](https://github.com/AYastrebov/sensus-gamepad) (MIT) ships a `usbd` client DLL, `gamepad.dll` (16,384 B, sha256-prefix `5c92c5d6299d8d93`, release `v0.1.0-alpha` tag `384b8f0`), for **wired Xbox One pads**; the emulators SensNES and SenSNES9x carry it inside their own packages (undeclared in the manifest, so the unit never starts it standalone). Mechanism, read from the vendored integration (`ihupad.c`/`ihupad.h`) [analysis]:

- **Registration:** the app writes `HKLM\Drivers\USB\LoadClients\Default\255_71_208\Default\IhuPad` with `Dll` = its own path to `gamepad.dll`. The match triple is the pads' vendor-specific interface class — class/subclass/protocol `255/71/208` (`FF/47/D0`) — class-scoped like every other `LoadClients` row, so only Xbox One-class interfaces get claimed.
- **Re-bind:** a pad plugged in *before* registration belongs to `UsbDummyClient`; the client opens `DUM0:`…`DUM9:`, reads each device's interface descriptor (`DeviceIoControl 0x22200C`), and re-enumerates matching ones (`0x222008`) so `usbd` re-consults the table and attaches the new client [analysis: client-side; `usbd`'s re-dispatch path itself not decompiled].
- **Data plane:** a 4 KiB named shared-memory section, `IhuPad` — `magic` (`"PAD2"`) + seqlock (`seq` odd while the driver writes) + `attached/packets/errors` + state: button bitmask (A/B/X/Y, bumpers, stick clicks, View/Menu/Xbox), triggers 0–1023, sticks −32768…32767.
- **Crash hygiene:** the client runs **inside `usbd`** — a fault takes the unit down, and the unit re-opens its last app with the pad still in (a potential boot loop). The integration therefore counts attempts on disk *before* touching the registry, clears the count after 10 s of survival, and refuses to retry after three failures until the user explicitly forgives.

**Field record** [field: IHU 3.2, 2026-12-30, SensNES/SenSNES9x drives]: wired Xbox pad works in-car — **also through a USB hub, simultaneously with a storage stick**. That settles in production: runtime `LoadClients` registration is honored by `usbd`, the re-bind path works against already-attached `DUM` devices, hub power handles pad + stick together, and the shared-page handoff works from app userland.

Still open [open]: the HKLM entry outlives the app — `usbd`'s behavior against a dangling `Dll` (package uninstalled/moved) is untested; the blast radius of a client fault stays unit-wide (the three-strikes guard is app-side); other pad classes would need their own client (the entry is class-scoped).


## Storage: mounts, `\UH*` naming, no autoplay

Chain: `Mass_Storage_Class\6` → `USBDISK6.DLL`/`usbmsc.dll` (SCSI; `MediaChangeThread`) → block device → partition driver `MSPART` (`mspart.dll`, present) → FSD stack (provider cells: `FATFS` `Dll=exfat.dll` with `DisableAutoFormat=1`, `DisableAutoScan=1`, cache `diskcache.dll`, util `fatutil.dll` — so **FAT32 and exFAT both recognized, never auto-repaired**; `UDFS` `Dll=udfs.dll`, DVD role via `UDFS_MELCO`) → mount policy from **`SYSTEM\StorageManager\Profiles`** (cell-decoded from `default.hv`, UTF-16: `USBHDProfile` 1×): root sets `AutoMount=1`, `AutoPart=0`, `AutoFormat=0`, `PartitionDriverName=MSPART`, `Folder='Mounted Volume'`, and `ActivityEvent='PowerManager/ActivityTimer/SystemActivity'` (stick activity wakes the idle timer); `Profiles\USBHDProfile` sets `Name='USB Hard Disk Drive'` (1×), **`Folder=UH`**, `AutoMount=0`, with per-FS subkeys `NTFS\MountLabel=1` and `FATFS\MountLabel=1` + `DisableFormat=1` [analysis: structural cell decode — same grammar as the [driver registry](modules/driver-registry.md) parser].

Reading: USB volumes are named from **`Folder=UH`** — the `\UH*` roots the community reads from [field]. `DisableFormat=1` means the FSD will never auto-format a stick; `AutoMount=0` on the USB profile plus the OEM mount-check machinery in `NEventWatcher.exe` (`NDiskMountCheck::CheckMount … CreateFile Start/End` log strings, `NotifyMount`, volume-path template `\UH%d` — 1× UTF-16; `NUsbStorageMountThread` ASCII 6× + UTF-16 30×, incl. `GetDeviceNameToDskNo`, `SendScsiCmd`) says the **platform's storage handler performs/orchestrates the mount**, not the default FSD auto-mount [inferred — the exact mount call is a runtime question]. Mount numbering appears as two-digit roots `\UH10`…`\UH90` in OEM code: `LGD.dll` (log-drop daemon) searches `\UH10\*.*`…`\UH90\*.*` (9 candidates, 1× each) then writes `\UH10\LOG`…`\UH90\LOG` (1× each) with the summary log `"LGD :USB mount path Search completed (UH10~UH90,60 times): USB Mount Path not found : %d"` (1×); `wavedevHF.dll` scans `\UH10\`…`\UH90\` + `\UH\` (1× each); `Navi_Main.dll` uses `\UH60\TESTAUTO` (3× total) — a factory test-automation folder on the stick. Whether `UH10` is port-1/partition-0 or a device×10 scheme stays open [open].

**Autoplay: proven negative.** `Autorun`/`autorun` = 0× across the 407-module bank *and* all hives. Nothing on a stick is executed by the OS on insert [analysis]. What *does* exist: `AppLoader.exe` (boot chain, [boot OS](boot-os.md)) has an explicit `[AppLoader] LoadApplicationFromUSB err` (1×) path that runs **only after `debug mode Check OK` + `S502 check[OK]`** (1× each — debug-state gate via `PHYSICAL_MEMORY` reads), enumerates mass storage through `Drivers\USB\ClientDrivers\Mass_Storage_Class` (1×) with `IsUsbMassStorageClass` (2×), verifies files (`Verify OK`/`FileVerify`) and then mounts partitions (`MountPartition` 4×) before launching the app set. So USB-launched app loading is a *debug-mode* boot feature, while production app installation is the VBF/OTA chain ([store & install chain](store-install-chain.md)); community app deployment uses USB VBF per the OpenIHU SDK docs (community project, orig. x119) [community].

## Power, overcurrent, Vbus

- **HCD/hub layer**: both HCDs run a `HubStatusChangeThread` that logs `"addr %d port %d over current!"` and `"…Recovery over current!"` (2× / 1× UTF-16 each in `ehci.dll`; same pair in `ohci2.dll`) and refuses bad power combos: `"cannot attach high-power device to a bus-powered hub"` (1× each), `"USB specification does not allow more than %d hubs in a row"` (1× each) [analysis].
- **Port level (`HFS1`)**: dedicated `USBBCThread` (USB Battery Charging) and `VBusResetThread` — logs `"Vbus on."`, `"Vbus off."`, `"PortReset assert/negate Detected."` (1× each) and registry knob `OVCSleepTime=300000` (units undetermined — likely ms×10³/µs, open); Vbus cut is therefore per-port and software-recoverable [machine table + strings].
- **App layer**: `NUsbOverCurrentEvent` is a [NEventWatcher](modules/NEventWatcher.md) event class (RTTI 8× in `NEventWatcher.exe`, 13× in NDeviceLib) alongside `NUsbHubDeviceEvent`/`NUsbConnectStatusEvent`; the monitoring side is `NUsbBasicHandler` (13× ASCII) polling `Drivers\USB\ConnectStatus` (1×) with `IOCTL_USB_DISABLE_DEVICE` (2×) as the kill switch; cyclic logs `CLS_USBB/USBS/USBM.LOG` (1× each) [analysis]. The *raising* code path has no distinct literal string — static says "NEventWatcher raises it from its USB handlers", precise trigger condition is runtime [partial].

## Homebrew notes

- **Stick = config channel is proven practice** [field]: test apps in the community read config from every `\UH*` root because OEM code itself fans over `\UH10…UH90` (§storage) — enumerate the same way; nothing autoruns, so your app must be launched (store chain, debug-mode boot, or user action).
- **Pad/hub field results (2026-12-30)**: the §Gamepad lane route is proven in-car — wired Xbox pad through a USB hub, simultaneously with a storage stick, in two emulator packages. What survives from the old test spec: the `\UH*` volume-*numbering* semantics with two volumes still ride on OQ42.
- **Wired NIC**: the function-mode gadget (`FNCM1:`/`FNCMVA1`) is provisioned end-to-end ([USB networking](connectivity.md#usb-networking)); what this page adds is that flipping the port is an `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION` on `URS1:` — reachable from code running on the M-CPU [proven interface; runtime untested].

## Open questions

1. **Who flips the port for a *non-CarPlay* function session?** NCM gadget has no URS consumer; candidates: service tooling, workshop flow, or NCM piggy-backing a CarPlay-triggered flip. Test: log `CreateFile("URS1:")` + `IOCTL_URS_*` calls during iPhone/CarPlay attach and during workshop sessions *(runtime)*. → proposed OQ40 in [open questions](open-questions.md).
2. **RESOLVED (2026-12-30)** — the runtime-registered custom client is proven in-car (§Gamepad lane); the direct class-3 → `UsbDummyClient` leg is mooted. → closed OQ41 in [open questions](open-questions.md).
3. **`\UH` numbering semantics** (`UH10…UH90` two-digit) + which code calls the mount given `AutoMount=0` on the USB profile *(runtime trace, one stick)*. → proposed OQ42.
4. **Accessory identities**: what physical devices are `0x06D3:0x6010` (ODPClass/`VUC_*`) and `0x0424:0x2510` (flexconnect) — dock interface box / SMSC hub on the console? Determines real port map + hub power budget *(bench + photos)*. → proposed OQ43.
5. `HsUsbFnInterruptEvent`: unset in factory hives — would a workshop VBF set it (EHCD event path)? *(compare a workshop-mode hive)*

## Evidence log (dated, append-only)

- 2026-12-29 — W6 pass (this page). String verification (ASCII + UTF-16LE, counts) in the exact cited modules: `URS1:` 1× in `usbehid.dll` **and** `ufnipod.dll` (bank-wide exhaustive); `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION` 9× / `_TO_HOST` 1× / `CURRENT_CONTROLLER_MODE` 1× / `IS_SWITCHABLE_PORT` 1× (USBHostFuncSw); `iPod_RoleSwitch` 1×, `iPod_GetSupported_Capabilities` 7×, `IOCTL_USB_CARPLAY_SUPPORTED_INFO` 2×, `wavedev_usbaudio.dll` 1×, `IOCTL_USB_CLIENT_LOAD` 5×, BSP paths `usbehid.c`/`usbehid_client.c` 1× each, `'UsbEHhid.dll'` 1× (usbehid); `UFN1:` 1×, `SetSerialNumber` 1× (ufnipod); `\Drivers\USB\FunctionDrivers` + `USBFN` + `a_alt_hnp_support` 1× each (ufnex); `FNCMVA1` 1×, `USBFN_NCM_DEVICE_ATTACH_EVENT` 4×, `DRV_FNCM.LOG` 1× (ufncdcncm); `HsUsbFnInterruptEvent` 1× UTF-16 in `ehci.dll` only (hives 0×); `over current!` 2×/1× per HCD + `Recovery over current!` 1×/1× + bus-power/hub-depth strings 1× each; `Drivers\USB\ConnectStatus` 1× in ehci/ohci/NEventWatcher; `S3ctlDrv.dll` 1× + `VspmIF.dll` 2× + `aoap.dll` 1× (usbd data block); `\UH10\*.*`…`\UH90\*.*` + `\UH10\LOG`…`\UH90\LOG` + search-summary 1× each (LGD); `\UH10\`…`\UH90\` + `\UH\` 1× each (wavedevHF); `\UH60\TESTAUTO` 3× (Navi_Main); `\UH%d` 1×, `NUsbOverCurrentEvent` 8×, `NUsbStorageMountThread` 36× combined, `IOCTL_USB_DISABLE_DEVICE` 2×, `CLS_USBB.LOG` 1× (NEventWatcher); `XBT1:` 1×, `BTPAN` 14× (BTCENDIS); `"USB ODP Class driver (1.0.1.1)"` 1×, `VUC_Open` 2× (ODPClass); `HCD%d:` 1× (hsehet); `LoadApplicationFromUSB`/`IsUsbMassStorageClass` 2×/`S502 check[OK]`/`debug mode Check OK`/`Verify OK` 1× each, Mass_Storage_Class key 1× (AppLoader). Structural hive decode (`default.hv`, WEC7 cell grammar per [driver registry](modules/driver-registry.md)): `SYSTEM\StorageManager\Profiles` root `AutoMount=1`, `PartitionDriverName=MSPART`, `ActivityEvent=PowerManager/ActivityTimer/SystemActivity` (2×); `USBHDProfile` `Folder=UH`, `AutoMount=0`, `Name='USB Hard Disk Drive'` 1×, subkeys `MountLabel=1` (both FS), `DisableFormat=1` (FATFS); provider cells `FATFS` = `Dll=exfat.dll` + `DisableAutoFormat=1` + `DisableAutoScan=1` + `Util=fatutil.dll` + `CacheDll=diskcache.dll`, `UDFS` = `Dll=udfs.dll`. Negative sweeps (all files, both encodings, 0×): `Autorun`/`autorun`; `usbcam`; `PictBridge`; `StillImage`; `HidD_`; `Joystick`; `hidusd`; `.vbf`; no `LoadClients`/`ClientDrivers` entry for class 3 anywhere in the machine table. sha256-12 recomputed for all cited binaries. MAC/serial cells observed in `USB\FunctionDrivers\*` and `usbecm` — described only, values excluded. No dumps or disassembly included.

- 2026-12-30 — §Gamepad lane added: mechanism read from the SensNES vendored integration (`src/ihupad.c`/`ihupad.h`, vendored 2026-12-30 from AYastrebov/sensus-gamepad@384b8f0 per its `third-party/gamepad/` notes — MIT; driver carries Rust `core`/`compiler_builtins` per its own THIRD-PARTY file); in-car + hub + simultaneous-stick operation field-recorded the same day in SensNES and SenSNES9x. OQ41 closed.
