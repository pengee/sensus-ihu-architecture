# Driver registry — Drivers load table

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/hive_strings.py` (`generated 2026-12-29T02:16:27Z`).
    Inputs: local `out/RAMIMAGE/files/default.hv` (path via argument; machine JSON to local `inventory/builtin_drivers.json`).

Evidence base: IHU 3.2 RAMIMAGE `files\default.hv`, plaintext-cell extraction, parsed 106 entries — parser caveats documented below. Key/value names are interface strings ([Legal & Ethics](../legal.md)).

## How extracted

`default.hv` is a Windows Embedded Compact 7 registry hive inside a MIKE container (magic `'MIKE'` at offset 8; total size u32 at 0x20 matches the file). The body is a flat sequence of plaintext cells (no `hbin` blocks): key cells carry tag `0xC000`, value cells `0xD000` — note these are the WEC7 tags, not the `0x6b`/`0x76` tags documented for older CE releases. Cells are linked: a key points at its first/last child and at its value list (values chain backwards via `prevId`). `tools/hive_strings.py` performs this **structural walk** (not a strings fallback): it roots at the `Drivers` key, enumerates every child key recursively, walks each value chain and decodes `REG_SZ`/`REG_DWORD` payloads. An entry is emitted for every key whose chain contains a `Dll` or `Prefix` value — i.e. the driver-load table proper.

## Caveats

- 349 offsets carry the value tag but violate the grammar (garbled legacy cells or unreferenced noise). A value chain stepping on one keeps the parseable values, skips the garbled cell and marks the entry **medium** confidence (list may be incomplete). This build: 0/106 entries demoted — the table above is entirely chain-complete.
- The storage/USB class drivers hang under `Drivers\RSMLD\ClientDrivers\Class` in this build (not `Drivers\BuiltIn`); the table lists the full subtree path in a column. The flash monitor key is `FDPM` — a raw string scan for `FDPML` is a key-name + following-size-field artifact.
- Scope is the `Drivers` subtree of this hive only (service keys under `Services` and class keys elsewhere are not merged). DWORD payloads render decimal, except address/mask values (`Memory`, `IOBase`, `Intr`, `RecArea*`) which render hex. Non `SZ`/`DWORD` types are in the JSON inventory only.

## Drivers load table

Sorted by Prefix, then key. Keys parsed: 184, entries: 106 (high: 106, medium: 0).

| Driver key | Path (under `Drivers`) | DisplayName | DLL | Prefix | Index | Other notable values | Confidence |
|---|---|---|---|---|---:|---|---|
| `Aoap_Class` | `USB\ClientDrivers\Aoap_Class` | — | — | `ACL` | — | — | high |
| `AOAP` | `RSMLD\ClientDrivers\Class\AOAP` | — | `aoap.dll` | `AOA` | — | Order=3 | high |
| `Settings` | `Unimodem\Settings` | — | — | `AT` | — | — | high |
| `BCO` | `BuiltIn\BCO` | — | `BCO.dll` | `BCO` | — | Order=3 | high |
| `BFE` | `BuiltIn\BFE` | `BFE services` | `bfe.dll` | `BFE` | 0 | Order=37, Flags=0x12 | high |
| `BT_A2DP` | `BuiltIn\BT_A2DP` | — | `bt_a2dp.dll` | `BTA` | 4 | Order=22 | high |
| `ccfgsvc` | `BuiltIn\ccfgsvc` | `Crypto Config Service` | `ccfgsvc.dll` | `CCS` | 0 | Order=1, Flags=0x1000 | high |
| `BT_DUN` | `BuiltIn\BT_DUN` | — | `bt_dun.dll` | `COM` | 4 | Order=22 | high |
| `CPUCOM` | `RSMLD\ClientDrivers\Class\CPUCOM` | — | `cpucom.dll` | `CPM` | 1 | ISTPriority=130 | high |
| `credsvc` | `BuiltIn\credsvc` | `CredentialManager` | `credsvc.dll` | `CRD` | 0 | Order=30, Flags=0x10 | high |
| `CryptoCell` | `RSMLD\ClientDrivers\Class\CryptoCell` | `CryptoCell Driver` | `CryptoCellDriver.dll` | `CRY` | 0 | Order=37, Priority256=200 | high |
| `Dsrc_Class` | `USB\ClientDrivers\Dsrc_Class` | — | — | `DCL` | — | — | high |
| `DumCtr` | `BuiltIn\DumCtr` | — | `DumCtr.dll` | `DMC` | — | Order=3 | high |
| `DSRC` | `BuiltIn\DSRC` | — | `DRC.dll` | `DRC` | — | Order=3 | high |
| `DRF` | `BuiltIn\DRF` | — | `DRF.dll` | `DRF` | — | Order=0 | high |
| `6` | `USB\ClientDrivers\Mass_Storage_Class\6` | — | — | `DSK` | — | IClass=`{A4E7EDDA-E575-4252-9D6B-4195D48BB865}` | high |
| `ATA_HDD` | `RSMLD\ClientDrivers\Class\ATA_HDD` | — | `twcache.dll` | `DSK` | 2 | Order=8, IClass=`{A4E7EDDA-E575-4252-9D6B-4195D48BB865}` | high |
| `DMARamDisk` | `RSMLD\ClientDrivers\Class\DMARamDisk` | `Windows CE Ramdisk Driver` | `DMARDSK.dll` | `DSK` | 3 | Order=4, IClass=`{A4E7EDDA-E575-4252-9D6B-4195D48BB865}` | high |
| `DVDWrap` | `BuiltIn\DVDWrap` | — | `DVDWrap.dll` | `DSK` | 4 | Order=20, IClass=`{A4E7EDDA-E575-4252-9D6B-4195D48BB865}` | high |
| `MMC1` | `BlockDevice\MMC1` | `Windows CE MMC Disk Driver` | `twcache.dll` | `DSK` | 0 | Order=1, Priority256=100, IClass=`{A4E7EDDA-E575-4252-9D6B-4195D48BB865}` | high |
| `DTD` | `BuiltIn\DTD` | — | `DTD.dll` | `DTD` | — | Order=0 | high |
| `Default` | `USB\LoadClients\Default\Default\Default` | — | `UsbDummyClient.dll` | `DUM` | — | — | high |
| `Dummy` | `USB\LoadClients\Default\Default\Default\Dummy` | — | `UsbDummyClient.dll` | `DUM` | — | — | high |
| `Dummy` | `USB\ClientDrivers\Dummy` | — | `UsbDummyClient.dll` | `DUM` | — | IClass=`{8AB5E661-EE28-46cb-A2E7-5DB3EEE1EF52}` | high |
| `CD` | `BuiltIn\CD` | — | `cd.dll` | `DVD` | — | Order=6 | high |
| `ECL` | `BuiltIn\ECL` | — | `EtherControl.dll` | `ECL` | 1 | Order=8, IClass=`{A32942B7-920C-486b-B0E6-92A702A99B35}` | high |
| `USBECM_CLASS` | `USB\LoadClients\Default\Default\2_6\USBECM_CLASS` | — | `usbecm.DLL` | `ECM` | 1 | Order=0 | high |
| `USBECM_CLASS` | `USB\ClientDrivers\USBECM_CLASS` | — | `usbecm.DLL` | `ECM` | — | IClass=`{CC5195AC-BA49-48a0-BE17-DF6D1B0173DD}` | high |
| `iPodAtcEx` | `BuiltIn\iPodAtcEx` | — | `iPodAtcWrapper.dll` | `EIP` | 2 | Order=8 | high |
| `iPodAtcIn` | `BuiltIn\iPodAtcIn` | — | `iPodAtcWrapper.dll` | `EIP` | 1 | Order=8 | high |
| `FDPM` | _(direct)_ | `FDP Manager Driver` | `FdpmDrv.dll` | `FDM` | 0 | Order=0 | high |
| `iPod_Class` | `USB\FunctionDrivers\iPod_Class` | `Apple Device` | `ufnipod.dll` | `FIP` | 1 | — | high |
| `FMD` | `BuiltIn\FMD` | — | `FMD.dll` | `FMD` | — | Order=6 | high |
| `FTD` | `BuiltIn\FTD` | — | `FTD.dll` | `FTD` | — | Order=6 | high |
| `EHCI` | `RSMLD\ClientDrivers\Class\EHCI` | — | `ehci.dll` | `HCD` | 2 | Order=21 | high |
| `EHCI1` | `RSMLD\ClientDrivers\Class\EHCI1` | — | `ehci.dll` | `HCD` | 4 | Order=21 | high |
| `EHCI2` | `RSMLD\ClientDrivers\Class\EHCI2` | — | `ehci.dll` | `HCD` | 6 | Order=21 | high |
| `OHCI` | `RSMLD\ClientDrivers\Class\OHCI` | — | `ohci2.dll` | `HCD` | 1 | Order=22 | high |
| `OHCI1` | `RSMLD\ClientDrivers\Class\OHCI1` | — | `ohci2.dll` | `HCD` | 3 | Order=22 | high |
| `OHCI2` | `RSMLD\ClientDrivers\Class\OHCI2` | — | `ohci2.dll` | `HCD` | 5 | Order=22 | high |
| `Audio_Class` | `USB\LoadClients\1452\Default\Default\Audio_Class` | — | `UsbEHid.dll` | `HID` | — | IClass=`{9D8649DC-1F1A-4c20-A5F4-1021B4446EDA}` | high |
| `Audio_Class` | `USB\ClientDrivers\Audio_Class` | — | `UsbEHid.dll` | `HID` | — | — | high |
| `Default` | `USB\LoadClients\1452\Default\Default` | — | `UsbEHid.dll` | `HID` | — | IClass=`{9D8649DC-1F1A-4c20-A5F4-1021B4446EDA}` | high |
| `IcmpCallout` | `BuiltIn\IcmpCallout` | — | `icmpcallout.dll` | `ICM` | — | Order=38 | high |
| `IKEEXT` | `BuiltIn\IKEEXT` | `IKEEXT service` | `ikeext.dll` | `IKE` | 0 | Order=513, Flags=0x12 | high |
| `IPC` | `BuiltIn\IPC` | — | `IPC.dll` | `IPC` | — | Order=8 | high |
| `IPDATC` | `BuiltIn\IPDATC` | — | `iPodAtc.dll` | `IPD` | — | Order=8 | high |
| `hsehet` | `USB\ClientDrivers\hsehet` | — | `hsehet.dll` | `JIG` | — | — | high |
| `LGD` | `BuiltIn\LGD` | — | `LGD.dll` | `LGD` | — | Order=0 | high |
| `LGW` | `BuiltIn\LGW` | — | `LGDWrap.dll` | `LGW` | — | Order=0 | high |
| `ALPCD` | `BuiltIn\ALPCD` | — | `alpcd.dll` | `LPC` | 2 | Order=1, IClass=`{2FB60E9B-3F2A-456C-8E3C-F0C4A090E3D0}` | high |
| `LVS` | `BuiltIn\LVS` | — | `lvs.dll` | `LVS` | — | Order=1 | high |
| `MMNGR` | _(direct)_ | `MemoryManagerDriver` | `MmngrDrv.dll` | `MEM` | 0 | Order=0 | high |
| `MLB` | `BuiltIn\MLB` | — | `MLB.dll` | `MLB` | — | Order=3 | high |
| `MON` | `BuiltIn\MON` | — | `MON.dll` | `MON` | — | Order=1 | high |
| `Netbios` | `BuiltIn\Netbios` | — | — | `NBT` | — | Order=17 | high |
| `USBNCM_CLASS` | `USB\LoadClients\Default\Default\2_13\USBNCM_CLASS` | — | `usbncm.DLL` | `NCM` | 1 | Order=0 | high |
| `USBNCM_CLASS` | `USB\ClientDrivers\USBNCM_CLASS` | — | `usbncm.DLL` | `NCM` | — | IClass=`{CC5195AC-BA49-48a0-BE17-DF6D1B0173DD}` | high |
| `NDIS` | `BuiltIn\NDIS` | — | `NDIS.Dll` | `NDS` | 0 | Order=24, Flags=0x2, IClass=`{A32942B7-920C-486b-B0E6-92A702A99B35}` | high |
| `NETLOG` | `BuiltIn\NETLOG` | — | `netlog.dll` | `NLG` | — | Order=36 | high |
| `NSIPROXY` | `BuiltIn\NSIPROXY` | — | `nsiproxy.dll` | `NSI` | 1 | Order=256, Flags=0x2 | high |
| `NSISVC` | `BuiltIn\NSISVC` | `NSI services` | `nsisvc.dll` | `NSI` | 0 | Order=257, Flags=0x12 | high |
| `ODPClass` | `USB\LoadClients\1747_24592\Default\Default\ODPClass` | — | `ODPClass.dll` | `ODP` | 7 | — | high |
| `ODPClass` | `USB\ClientDrivers\ODPClass` | — | `ODPClass.dll` | `ODP` | 7 | — | high |
| `Redir` | `BuiltIn\Redir` | — | `redir.dll` | `RDR` | 0 | Flags=0x2 | high |
| `RFT` | `BuiltIn\RFT` | — | `XBD.dll` | `RFT` | 1 | Order=18 | high |
| `RSMLD` | `BuiltIn\RSMLD` | — | `RSMLD.dll` | `RLD` | 4 | Order=4 | high |
| `Comm_Class` | `USB\LoadClients\Default\Default\2_2_255\Comm_Class` | — | `usbacm_rndis.dll` | `RND` | 1 | — | high |
| `Comm_Class` | `USB\LoadClients\Default\Default\224_1_3\Comm_Class` | — | `usbacm_rndis.dll` | `RND` | 1 | — | high |
| `usbacm_rndis` | `USB\ClientDrivers\usbacm_rndis` | `usbacm_rndis Remote NDIS usb Host Driver` | `usbacm_rndis.dll` | `RND` | — | Order=64 | high |
| `S3ctlDrv` | `RSMLD\ClientDrivers\Class\S3ctlDrv` | `S3CTRL Driver` | `S3ctlDrv.dll` | `S3C` | 0 | Order=0 | high |
| `Serial1` | `BuiltIn\Serial1` | — | `COM16550.Dll` | `SCI` | 4 | Order=9, Priority256=80 | high |
| `MMCBusDriver` | `RSMLD\ClientDrivers\Class\MMCBusDriver` | — | `mmcbus.dll` | `SDC` | — | Order=0, Priority256=100 | high |
| `SHM` | `RSMLD\ClientDrivers\Class\SHM` | — | `shm.dll` | `SHM` | 1 | RecAreaPhysAddr=0x58800000 | high |
| `SRD` | `BuiltIn\SRD` | — | `srd.dll` | `SRD` | — | Order=8 | high |
| `NTLMSSP_SVC` | `BuiltIn\NTLMSSP_SVC` | `NTLMSSP_SVC` | `ntlmssp_svc.dll` | `SSP` | 0 | Order=1, Flags=0x12 | high |
| `SUBCPU_SCIF` | `BuiltIn\SUBCPU_SCIF` | — | `SUBCPU_SCIF.Dll` | `SUB` | 2 | Order=0 | high |
| `SYS` | `BuiltIn\SYS` | — | `SYS.dll` | `SYS` | — | Order=0 | high |
| `TUSB3410` | `USB\ClientDrivers\TUSB3410` | — | — | `TFW` | — | — | high |
| `UFN` | `RSMLD\ClientDrivers\Class\UFN` | — | `ufnex.dll` | `UFN` | 1 | Order=2, Priority256=100, IClass=`{E2BDC372-598F-4619-BC50-54B3F7848D35}=%b; {6F40791D-300E-44E4-BC38-E0E63CA8375C}=%b; {A32942B7-920C-486b-B0E6-92A702A99B35}` | high |
| `usbhub` | `USB\ClientDrivers\usbhub` | — | `usbhub.dll` | `UHB` | — | IClass=`{87B2EE4D-662A-4FC0-B27C-55E59138CB87}` | high |
| `NDISUIO` | `BuiltIn\NDISUIO` | — | `ndisuio.dll` | `UIO` | 1 | Order=38, Flags=0x2 | high |
| `flexconnect` | `USB\ClientDrivers\flexconnect` | — | `flexconnect.dll` | `URS` | 2 | — | high |
| `HFS1` | `RSMLD\ClientDrivers\Class\HFS1` | — | `USBHostFuncSw.dll` | `URS` | 1 | Order=16, ISTPriority=100 | high |
| `UVCSCMN` | _(direct)_ | `UVCS Driver` | `uvcs_cmn.dll` | `VCP` | 1 | Order=1, Priority256=251 | high |
| `VSPM` | _(direct)_ | `VSP Manager` | `VspmDrv.dll` | `VSM` | 0 | Order=0 | high |
| `WAPIMAN` | `BuiltIn\WAPIMAN` | — | `waveapi.dll` | `WAM` | 1 | Order=5, Flags=0x2, Priority256=130 | high |
| `ExtAudio_Class` | `USB\ClientDrivers\ExtAudio_Class` | — | `wavedev_usbaudio.dll` | `WAV` | — | Priority256=120 | high |
| `ExtAudio_Class` | `USB\LoadClientsExt\Default\Default\1\ExtAudio_Class` | — | `wavedev_usbaudio.dll` | `WAV` | — | Priority256=120 | high |
| `WaveDevCA1` | `BuiltIn\WaveDevCA1` | — | `wavedevCA1.dll` | `WAV` | 5 | Order=3, Priority256=96 | high |
| `WaveDevHF` | `BuiltIn\WaveDevHF` | — | `wavedevHF.dll` | `WAV` | 1 | Order=3, Priority256=96 | high |
| `WaveDevRG1` | `BuiltIn\WaveDevRG1` | — | `wavedevRG1.dll` | `WAV` | 6 | Order=3, Priority256=96 | high |
| `WaveDevRG2` | `BuiltIn\WaveDevRG2` | — | `wavedevRG2.dll` | `WAV` | 7 | Order=3, Priority256=96 | high |
| `WaveDev_ho` | `BuiltIn\WaveDev_ho` | — | `wavedev_ho.dll` | `WAV` | 3 | Order=3, Priority256=96 | high |
| `Ws2Serv` | `BuiltIn\Ws2Serv` | — | `ws2serv.dll` | `WSS` | 1 | Order=37, Flags=0x12 | high |
| `XBC` | `BuiltIn\XBC` | — | `XBD.dll` | `XBC` | 1 | Order=21 | high |
| `XBD` | `BuiltIn\XBD` | — | `XBD.dll` | `XBD` | 1 | Order=17 | high |
| `XCBTStack` | `BuiltIn\XCBTStack` | — | `xbtprot.dll` | `XBT` | 1 | Order=20 | high |
| `AFD` | `BuiltIn\AFD` | — | `AFD.Dll` | — | — | Order=36, Flags=0x2 | high |
| `BuiltIn` | _(direct)_ | — | `BusEnum.dll` | — | — | Flags=0x8, IClass=`{B3CC6EBA-5507-4196-8E41-2BF42E4A47C9}=%b; {6F40791D-300E-44E4-BC38-E0E63CA8375C}=%b` | high |
| `flexconnect` | `USB\LoadClients\1060_9520\0\255\flexconnect` | — | `flexconnect.dll` | — | — | — | high |
| `NCM` | `USB\FunctionDrivers\NCM` | `USBFN CDC-NCM` | `ufncdcncm.dll` | — | — | — | high |
| `PPP` | `BuiltIn\PPP` | — | `PPP.Dll` | — | — | Order=38, Flags=0x2 | high |
| `ServicesFilter` | `Filters\{299A39FC-4CF2-4c18-9A17-2F097601DF33}\ServicesFilter` | — | `servicesFilter.dll` | — | — | Order=0 | high |
| `TAPI` | `BuiltIn\TAPI` | — | `TAPI.dll` | — | — | Order=26, Flags=0x2 | high |
| `usbhub` | `USB\LoadClients\Default\9\Default\usbhub` | — | `usbhub.dll` | — | — | — | high |

Full fidelity (all values, raw types, cell offsets) in the local inventory `builtin_drivers.json`; this page only carries the load-relevant projection.
