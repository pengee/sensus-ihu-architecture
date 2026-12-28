# Module index

??? warning "Generated file — do not edit by hand"
    Regenerate: `python tools/inventory.py <extract-dir> .` (`generated 2026-12-28T23:35:19Z`). Buckets are heuristic triage; dossiers override.

Evidence base: IHU 3.2 full eMMC capture, RAMIMAGE bank A unless noted.
¹ First 12 hex chars of the file's SHA-256 (full hashes in the local JSON inventory).

## Bank diffs

- RAMIMAGE vs RAMIMAGE2 (OTA A/B banks): `0` only-in-A, `0` only-in-B
- SWDL vs SWDL2: `0` only-in-A, `0` only-in-B
- Modules in RAMIMAGE but not in the SWDL recovery bank: `103`

## RAMIMAGE — 407 modules

### `misc` — 231

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `AppLanguageLib.dll` | 394 | `98884e776bfd` | 4 | 16 |
| `AppProfileLib.dll` | 6 | `b7a5d770bba1` | 2 | 7 |
| `BCO.dll` | 40 | `4376f991be3c` | 1 | 10 |
| `CPManager.dll` | 112 | `46fa67a5d593` | 5 | 313 |
| `CRYS.dll` | 54 | `1292d715b0ad` | 3 | 84 |
| `CRYS_SST.dll` | 20 | `e9cadfdccad4` | 2 | 19 |
| `DRF.dll` | 50 | `25d60b2e8622` | 1 | 10 |
| `DTD.dll` | 106 | `cdef3b136898` | 1 | 10 |
| `DVDWrap.dll` | 22 | `8f97f837b00d` | 1 | 10 |
| `DllHeapInfoExt.dll` | 34 | `2220af79e4bb` | 2 | 1 |
| `DlnaLib.dll` | 1,538 | `b42a14aa23c0` | 6 | 679 |
| `DumCtr.dll` | 20 | `0a84439d3697` | 1 | 11 |
| `EtherControl.dll` | 20 | `661395152a8f` | 2 | 10 |
| `FMD.dll` | 21 | `c60acde4a07f` | 1 | 10 |
| `FTD.dll` | 30 | `0edc0ffefa69` | 1 | 10 |
| `FdpmDrv.dll` | 27 | `7f241f4551d2` | 2 | 5 |
| `FdpmIF.dll` | 17 | `4fabf9ca72fd` | 1 | 5 |
| `FontEngine.dll` | 160 | `8095c29fefea` | 3 | 26 |
| `FontLib.dll` | 116 | `12c0189b133a` | 5 | 469 |
| `GestureLib.dll` | 74 | `aba13c25fba9` | 4 | 143 |
| `GweUser.exe` | 104 | `d67a3268c894` | 1 | 0 |
| `HMIFacadeLib.dll` | 52 | `142c6eba3a67` | 6 | 33 |
| `HMI_TTSUtility.dll` | 30 | `7f0d42057990` | 3 | 64 |
| `INIT.dll` | 12 | `6bd09be0db5a` | 2 | 4 |
| `JITDbgrDLL.dll` | 38 | `bdccb67704fa` | 2 | 3 |
| `JITDbgrEXE.exe` | 14 | `f695bb5633a9` | 1 | 0 |
| `LGD.dll` | 74 | `5f689ebc511a` | 3 | 10 |
| `LGDWrap.dll` | 14 | `65748cc994c8` | 1 | 10 |
| `LVS.dll` | 62 | `912fe631103d` | 1 | 10 |
| `MLB_MEP.dll` | 25 | `50d8bce95007` | 4 | 1 |
| `MmngrDrv.dll` | 17 | `baa21e60af77` | 1 | 10 |
| `MmngrIF.dll` | 17 | `880d7d792642` | 1 | 2 |
| `ODPClass.dll` | 26 | `ef9a5efd2f0d` | 1 | 18 |
| `Perf_log.exe` | 62 | `0b0a10b306f5` | 2 | 0 |
| `Phonetizer.dll` | 806 | `595412e3a0f7` | 9 | 305 |
| `PhysicalMemory.dll` | 12 | `3d2a40f92bfe` | 1 | 3 |
| `RNCommLib.dll` | 56 | `048f09b56e2d` | 5 | 140 |
| `RNLogGeneratorLib.dll` | 27 | `624befb2c35d` | 4 | 58 |
| `RSMLD.dll` | 23 | `b69d1e32f551` | 1 | 10 |
| `S3ctlDrv.dll` | 13 | `f399fa2c0375` | 2 | 10 |
| `S3ctlIF.dll` | 16 | `5bc562ee1650` | 1 | 7 |
| `SEP.dll` | 13 | `6dab0851846f` | 3 | 25 |
| `SPCacheLib.dll` | 96 | `090c302a098a` | 3 | 16 |
| `SPCoreLib.dll` | 16 | `2879061776ad` | 3 | 10 |
| `SRD.dll` | 14 | `c2bfeee39f52` | 1 | 10 |
| `SST6.dll` | 30 | `573f76a45365` | 3 | 64 |
| `SUBCPU_SCIF.dll` | 30 | `b67491b5e50d` | 1 | 10 |
| `SYS.dll` | 43 | `8d3f851b41a5` | 1 | 10 |
| `StreamCacheLib.dll` | 12 | `0540b8c8437d` | 3 | 8 |
| `StreamCoreLib.dll` | 13 | `04f822f3650a` | 3 | 23 |
| `StreamProtocolLib.dll` | 91 | `7afd4ebcb001` | 5 | 59 |
| `SystemSettingLIB.dll` | 17 | `aad7b201e661` | 2 | 15 |
| `USBHostFuncSw.dll` | 22 | `4df86d02a071` | 1 | 10 |
| `UsbDummyClient.dll` | 20 | `fb097270814d` | 1 | 11 |
| `VOS6.dll` | 9 | `95a72390a16e` | 1 | 17 |
| `VspmDrv.dll` | 54 | `d91d6c9dda3a` | 2 | 10 |
| `VspmIF.dll` | 17 | `c2ec6832249e` | 1 | 4 |
| `WSCF.dll` | 1,156 | `ff74e1479ea8` | 6 | 33 |
| `XBD.dll` | 110 | `bb689fd8b033` | 1 | 30 |
| `afd.dll` | 141 | `530e656b0ad3` | 4 | 3 |
| `alpcd.dll` | 36 | `dea0f867c4a2` | 1 | 5 |
| `aoap.dll` | 91 | `6e42f9226967` | 1 | 13 |
| `aoap_class.dll` | 12 | `f8ebd940a57a` | 1 | 9 |
| `asyncmac.dll` | 18 | `85477c33735b` | 3 | 1 |
| `autocomp.dll` | 22 | `9d9a5df0cc4f` | 1 | 22 |
| `autopmapi.dll` | 10 | `78b6ee344642` | 1 | 3 |
| `bfe.dll` | 288 | `abe3c3e9c994` | 3 | 6 |
| `bt_a2dp.dll` | 46 | `fac8659203b2` | 1 | 10 |
| `bt_dun.dll` | 62 | `45e58bdd69be` | 1 | 10 |
| `busenum.dll` | 18 | `f50a7bba6b7d` | 2 | 7 |
| `ccfgsvc.dll` | 72 | `b55371cdbf07` | 1 | 10 |
| `cd.dll` | 67 | `5770d73df573` | 1 | 10 |
| `cdfs.dll` | 22 | `53c175fe563e` | 2 | 31 |
| `cdrom.dll` | 26 | `114136d70ea2` | 2 | 20 |
| `ceddk.dll` | 26 | `bebe9b7631b9` | 1 | 80 |
| `celan_felic_r8a7790.dll` | 44 | `57d426c6966c` | 2 | 2 |
| `cereg.dll` | 70 | `1fcf7b9ea499` | 1 | 21 |
| `client_um.dll` | 705 | `84fcade22859` | 1 | 144 |
| `com16550.Dll` | 35 | `84f091f842d9` | 2 | 10 |
| `cpucom.dll` | 22 | `4083acfcc11e` | 2 | 5 |
| `credprov.dll` | 10 | `78c140df4ec3` | 1 | 6 |
| `credsvc.dll` | 52 | `c6c9875788fc` | 1 | 11 |
| `cxport.dll` | 27 | `be851a9994d7` | 2 | 56 |
| `dcl.dll` | 30 | `266e7d22023e` | 1 | 11 |
| `dcomssd.dll` | 91 | `94aa94c85ec6` | 3 | 3 |
| `dllhost.exe` | 13 | `800fc3f33cb0` | 2 | 0 |
| `downmixer.dll` | 8 | `aa7ed91dfb24` | 1 | 4 |
| `dps.dll` | 14 | `bee9aee0105f` | 1 | 7 |
| `dps_autoapp.dll` | 17 | `46f4a95f70bc` | 2 | 12 |
| `drc.dll` | 48 | `97c17cc7c724` | 1 | 12 |
| `eMMCMntErr.dll` | 20 | `5557a935dd34` | 3 | 1 |
| `ehci.dll` | 98 | `efc89f0b6ec9` | 2 | 10 |
| `fatutil.dll` | 64 | `482881c4bc9e` | 1 | 10 |
| `flexconnect.dll` | 17 | `6f1bd4840d51` | 1 | 9 |
| `fpcrt.dll` | 78 | `bd920f320565` | 1 | 95 |
| `fwpkclnt.dll` | 102 | `636a852d65ab` | 5 | 113 |
| `fwpuclnt.dll` | 109 | `af2f37f384d9` | 3 | 79 |
| `gb18030.dll` | 220 | `91579a96385e` | 1 | 3 |
| `genericdca.dll` | 5 | `63ab0975f3a2` | 1 | 7 |
| `glslcompiler.dll` | 463 | `231a31ca7e6a` | 3 | 7 |
| `gwes.dll` | 820 | `d5510b685274` | 1 | 25 |
| `hd.dll` | 26 | `d89a6d30587f` | 0 | 2 |
| `hsehet.dll` | 18 | `2b403bd4666b` | 1 | 9 |
| `httpd.dll` | 102 | `54ca42465d00` | 2 | 15 |
| `icmpcallout.dll` | 10 | `e228189651d0` | 3 | 10 |
| `ikeext.dll` | 404 | `ff2bc0174bb6` | 8 | 5 |
| `iphlpapi.dll` | 94 | `b4b04488df90` | 5 | 164 |
| `ipnat.dll` | 144 | `92c023049ddf` | 6 | 10 |
| `ipv6.exe` | 21 | `2f2467deb4d8` | 4 | 0 |
| `k.MmngrIF.dll` | 12 | `3bd1b7014608` | 1 | 2 |
| `k.VspmIF.dll` | 12 | `edc5fb508879` | 1 | 4 |
| `k.ata_hdd.dll` | 42 | `9078eda88d99` | 1 | 10 |
| `k.autocomp.dll` | 22 | `a3f52094d537` | 1 | 22 |
| `k.ceddk.dll` | 26 | `e4d5e38b4647` | 1 | 80 |
| `k.cereg.dll` | 66 | `47ac90eaa9f9` | 1 | 21 |
| `k.cxport.dll` | 26 | `a29b2ec3dd88` | 2 | 56 |
| `k.dps.dll` | 9 | `412e770c25fe` | 1 | 7 |
| `k.dps_autoapp.dll` | 12 | `37ef726f4f3a` | 2 | 12 |
| `k.fatutil.dll` | 62 | `739d7fa18529` | 1 | 10 |
| `k.fpcrt.dll` | 78 | `54d62ca3dc9f` | 1 | 95 |
| `k.iphlpapi.dll` | 94 | `8ce7b0363964` | 4 | 164 |
| `k.locale.dll` | 144 | `a2b78f6b7436` | 1 | 28 |
| `k.logdef.dll` | 15 | `649b0cfd7df6` | 1 | 14 |
| `k.mmtimer.dll` | 14 | `1d2faa053800` | 1 | 10 |
| `k.msasn1.dll` | 46 | `aea46d6f766f` | 1 | 139 |
| `k.normalize.dll` | 26 | `4c20c97b9a3c` | 1 | 7 |
| `k.nspm.dll` | 13 | `bbd3001083b6` | 1 | 1 |
| `k.rpcrt4.dll` | 324 | `d24950ef6de5` | 2 | 108 |
| `k.shaping.dll` | 175 | `c6f7c0662c2a` | 2 | 9 |
| `k.sorting.dll` | 38 | `c46f416c490f` | 1 | 2 |
| `k.spnego.dll` | 40 | `5f61277b98b2` | 3 | 2 |
| `k.toolhelp.dll` | 17 | `368edeabf3d6` | 1 | 14 |
| `k.uspce.dll` | 426 | `942972678815` | 3 | 52 |
| `k.wspm.dll` | 10 | `84bd58c0157f` | 1 | 1 |
| `kernel.dll` | 326 | `8e556a1af613` | 0 | 0 |
| `keyiso.dll` | 18 | `9b93a7fc1220` | 2 | 11 |
| `kitl.dll` | 74 | `9ecc217ccdc6` | 0 | 0 |
| `l2tp.dll` | 78 | `e764d1e4bc70` | 6 | 2 |
| `libomxr_cnvosdep.dll` | 13 | `d93248bd6d19` | 2 | 22 |
| `libomxr_cnvpfdp.dll` | 29 | `1b94b5b1a6d9` | 4 | 1 |
| `libomxr_utility.dll` | 18 | `fd34e0a4959c` | 2 | 58 |
| `libomxr_uvcs_udf.dll` | 16 | `30e3b2ab5a57` | 2 | 5 |
| `locale.dll` | 146 | `8912109bdcd8` | 1 | 28 |
| `logdef.dll` | 15 | `f416688087dc` | 1 | 14 |
| `lpcd.dll` | 26 | `11490a81d035` | 1 | 8 |
| `lpcrt.dll` | 9 | `98c718511f66` | 2 | 17 |
| `mbridge.dll` | 50 | `978d4676aeee` | 3 | 11 |
| `mgtt_o.dll` | 194 | `72ceae92446d` | 2 | 7 |
| `mlang.dll` | 200 | `e057ae5a6cc0` | 3 | 16 |
| `mlb.dll` | 36 | `9e61c71103ca` | 1 | 11 |
| `mmc.dll` | 90 | `388de719e60c` | 2 | 12 |
| `mmcbus.dll` | 14 | `0279e686bc20` | 2 | 14 |
| `mmtimer.dll` | 14 | `73b43d93c85e` | 1 | 10 |
| `msasn1.dll` | 48 | `2731f874d835` | 1 | 139 |
| `mspart.dll` | 29 | `dbcc996cf2e9` | 2 | 18 |
| `msvcr90.dll` | 35 | `c31093f0a864` | 1 | 36 |
| `oalioctl.dll` | 12 | `581081a29ad4` | 1 | 2 |
| `ohci2.dll` | 72 | `eed64e461841` | 2 | 10 |
| `osaxst0.dll` | 14 | `7ec3ec006f8c` | 1 | 2 |
| `osaxstd.dll` | 74 | `aa0e6964696e` | 1 | 3 |
| `ping.exe` | 20 | `8c2017212bef` | 3 | 0 |
| `ppp.dll` | 105 | `79911d0aa8d4` | 6 | 18 |
| `quartz.dll` | 356 | `221980f092a8` | 4 | 3 |
| `redir.dll` | 148 | `7b4064fe0bf8` | 3 | 35 |
| `regenum.dll` | 16 | `8e2b08ebe97c` | 1 | 3 |
| `relfsd.dll` | 36 | `b9e10b786e08` | 2 | 41 |
| `relfsdext.dll` | 12 | `6a86f15352cc` | 1 | 1 |
| `romfsd.dll` | 13 | `0bc3defed35b` | 2 | 26 |
| `route.exe` | 34 | `509f6c83e7ec` | 4 | 0 |
| `rpcrt4.dll` | 338 | `a73e72a6213c` | 2 | 108 |
| `rpcrt4legacy.dll` | 302 | `0892b941e9fc` | 3 | 391 |
| `services.exe` | 18 | `5132401dfc24` | 1 | 0 |
| `servicesEnum.dll` | 22 | `774e7660f03f` | 2 | 7 |
| `servicesStart.exe` | 12 | `8b8ac0405cf7` | 1 | 0 |
| `servicesd.exe` | 26 | `95c927fef7a6` | 1 | 0 |
| `shaping.dll` | 178 | `8f20767f3a7b` | 2 | 9 |
| `shlwapi.dll` | 172 | `8a6da6565a49` | 3 | 302 |
| `smbconfig.dll` | 12 | `03678927229d` | 1 | 7 |
| `smbserver.dll` | 196 | `dcedb58e093f` | 5 | 10 |
| `sorting.dll` | 39 | `ac46a3307ca4` | 1 | 2 |
| `spms.dll` | 17 | `b35bedd04e09` | 1 | 1 |
| `spnego.dll` | 42 | `e3b56d4d183c` | 3 | 2 |
| `sqapi.dll` | 76 | `61b38a5f25d9` | 1 | 29 |
| `src.dll` | 106 | `b357b587b257` | 1 | 8 |
| `ssbmode.exe` | 16 | `6a5dbf8851e4` | 2 | 0 |
| `t9write-cjk.dll` | 226 | `71a2753c908c` | 1 | 35 |
| `t9write-ucr.dll` | 192 | `5743714519df` | 1 | 35 |
| `t9write.dll` | 288 | `a7b470af9b18` | 1 | 39 |
| `tapi.dll` | 72 | `d96f06426d91` | 1 | 2 |
| `tfw.dll` | 14 | `c2926f838022` | 1 | 11 |
| `timezones.dll` | 28 | `ed4a996e813d` | 0 | 0 |
| `toolhelp.dll` | 21 | `e001f7ed881a` | 1 | 14 |
| `tuxera_ntfs.dll` | 328 | `d47be58bc473` | 2 | 33 |
| `twcache.dll` | 26 | `21344dbe8011` | 1 | 11 |
| `twcfsflt.dll` | 13 | `1cc452916bbf` | 2 | 35 |
| `udfs.dll` | 50 | `b6eaad015aba` | 2 | 32 |
| `udfs_melco.dll` | 30 | `e2d3bc9c1a40` | 2 | 31 |
| `ufncdcncm.dll` | 132 | `82013bda11f0` | 3 | 3 |
| `ufnex.dll` | 84 | `3aa062f816b5` | 2 | 9 |
| `ufnipod.dll` | 27 | `e1a3cfbc64b2` | 2 | 10 |
| `uiproxy.dll` | 12 | `09deb54b234e` | 1 | 8 |
| `unimodem.dll` | 48 | `572b4ecafd43` | 1 | 3 |
| `upnpcapi.dll` | 44 | `476f68f77a42` | 6 | 25 |
| `upnpctrl.dll` | 130 | `2da6b1b9a946` | 7 | 4 |
| `upnphost.dll` | 48 | `92150a869e83` | 4 | 4 |
| `upnploader.dll` | 14 | `d6fdcc4b0877` | 4 | 10 |
| `upnpsvc.dll` | 114 | `304aaa1d598b` | 7 | 12 |
| `urlmon.dll` | 565 | `4d5c7c65bc27` | 5 | 111 |
| `usbacm_rndis.dll` | 66 | `69d44cf45282` | 2 | 4 |
| `usbd.dll` | 39 | `dbb416b8da6e` | 2 | 18 |
| `usbecm.dll` | 44 | `f835bebaabc5` | 2 | 2 |
| `usbhub.dll` | 18 | `1e5403119a40` | 1 | 9 |
| `usbncm.dll` | 44 | `470cbc42d9b4` | 2 | 2 |
| `usc.dll` | 1,076 | `f140e87dd435` | 1 | 18 |
| `uspce.dll` | 432 | `bf88592b0200` | 3 | 52 |
| `uvcs_cmn.dll` | 22 | `2f2bbfb265da` | 1 | 7 |
| `vautov5.dll` | 2,016 | `ab73b692d478` | 1 | 23 |
| `ve.dll` | 4,908 | `3a8c642d54cb` | 1 | 26 |
| `veim.dll` | 19 | `3866d8ee5543` | 4 | 22 |
| `vocon3200_asr.dll` | 1,906 | `5ed41417100b` | 4 | 466 |
| `vocon3200_base.dll` | 306 | `dc323aa73261` | 2 | 766 |
| `vocon3200_platform.dll` | 16 | `166177b97147` | 1 | 80 |
| `vocon3200_pron.dll` | 1,879 | `719987a8501e` | 3 | 107 |
| `vocon_ext_heap.dll` | 21 | `08f4caa8d6c6` | 1 | 9 |
| `vocon_ext_stream.dll` | 11 | `cf71760bfa16` | 1 | 11 |
| `wininet.dll` | 662 | `7f7865c4e304` | 3 | 181 |
| `wininetui.dll` | 12 | `2f3f24abaa93` | 1 | 2 |
| `winnsi.dll` | 10 | `dbb7827eaa37` | 2 | 6 |
| `wspm.dll` | 10 | `e0fbd2e2f8b4` | 1 | 1 |
| `xBtProt.dll` | 562 | `e389d4b8ceca` | 2 | 10 |
| `zlib.dll` | 42 | `aa70dcfeb086` | 1 | 18 |

### `media` — 62

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `AAPSourceFilter.dll` | 58 | `a46a8fab2b87` | 2 | 5 |
| `ASFAVSplitter.dll` | 160 | `4a19d8826b8c` | 2 | 4 |
| `AVIAVSplitter.dll` | 160 | `048d6e2125cd` | 2 | 4 |
| `AuditLogLib.dll` | 31 | `58663b6ac1ae` | 4 | 74 |
| `DLNASourceFilter.dll` | 70 | `fe5c4ff07b4c` | 3 | 4 |
| `DSFilterGetConst.dll` | 12 | `a62fdff04d99` | 1 | 1 |
| `DecoderFilterH264.dll` | 90 | `c7cb68939f5e` | 3 | 5 |
| `DecoderFilterMp2v.dll` | 86 | `b797c840f218` | 3 | 5 |
| `DecoderFilterMp4v.dll` | 90 | `e43eae9b82d8` | 3 | 5 |
| `DecoderFilterVc1.dll` | 86 | `91c84c11bec5` | 3 | 5 |
| `DivXAVSplitter.dll` | 637 | `5136667b5cab` | 4 | 5 |
| `DivXAVSplitterPULL.dll` | 658 | `bd36d4c28b63` | 4 | 5 |
| `DivXSubtitleDecoder.dll` | 99 | `1b3fe363d309` | 2 | 4 |
| `DivXVideoDecoder.dll` | 94 | `615f4acae70b` | 4 | 5 |
| `DivXVideoRenderer.dll` | 58 | `043474911fd5` | 3 | 5 |
| `FilterCommon.dll` | 40 | `c95014d1adae` | 1 | 57 |
| `MKVAVSplitter.dll` | 144 | `43048c39621e` | 2 | 4 |
| `MP4AVSplitter.dll` | 180 | `1e2328a143e2` | 2 | 4 |
| `MP4Splitter.dll` | 101 | `6fe29cee40f8` | 3 | 6 |
| `MPGAVSplitter.dll` | 160 | `f0b8ae9af405` | 2 | 4 |
| `MelcoDecoder_ARM.dll` | 119 | `312db4d773c6` | 1 | 2 |
| `MelcoEncoder_ARM.dll` | 178 | `50476b2a292b` | 1 | 5 |
| `MicroDVDParser.dll` | 86 | `db79cf6da27e` | 2 | 4 |
| `SSAParser.dll` | 90 | `87ef95aa1bf1` | 2 | 4 |
| `StreamingSourceFilter.dll` | 68 | `a8dd6605b4ae` | 3 | 31 |
| `SubRipParser.dll` | 82 | `5db2f5a8e385` | 2 | 4 |
| `SubTitleDecoder.dll` | 222 | `3c37112c8e53` | 3 | 5 |
| `SubViewerParser.dll` | 82 | `0fb2c0b5f509` | 2 | 4 |
| `WindowsCodecs.dll` | 974 | `04e391374ec0` | 3 | 115 |
| `WindowsCodecsExt.dll` | 204 | `8b594de97567` | 4 | 3 |
| `aacdecfilter_adif.dll` | 68 | `39ae102737ec` | 2 | 5 |
| `aacdecfilter_adts.dll` | 68 | `40b2ad78d2bf` | 2 | 5 |
| `aacdecfilter_raw.dll` | 68 | `7a19b30eed70` | 2 | 5 |
| `aaclcdec.dll` | 98 | `62e8c8acc93c` | 1 | 15 |
| `aacparser.dll` | 98 | `18958a3f2195` | 3 | 7 |
| `ac3decfilter.dll` | 112 | `b14dbefa8c21` | 2 | 5 |
| `downmixerfilter.dll` | 60 | `a0e1a8cd6900` | 2 | 5 |
| `flacdec.dll` | 26 | `6b870996e88f` | 1 | 6 |
| `flacdecfilter.dll` | 60 | `143c7abca80d` | 2 | 5 |
| `flacparser.dll` | 90 | `8747ac824756` | 3 | 7 |
| `heaacv2dec.dll` | 170 | `d2df320f76ec` | 1 | 14 |
| `k.waveapic.dll` | 76 | `64517e7a4682` | 1 | 82 |
| `mp3dec.dll` | 64 | `7d8d8a057c8a` | 1 | 6 |
| `mp3decfilter.dll` | 60 | `da6a3e20f083` | 2 | 5 |
| `mp3parser.dll` | 94 | `dbeac091cebf` | 3 | 7 |
| `sbcdec.dll` | 14 | `e8e21a3160c5` | 1 | 8 |
| `sbcdecfilter.dll` | 60 | `37ad3dd0c81d` | 2 | 5 |
| `servicesFilter.dll` | 18 | `4bc7843c1292` | 2 | 1 |
| `srcfilter.dll` | 60 | `f3cbd15c4fe3` | 2 | 5 |
| `waveapi.dll` | 74 | `8456ed2566ac` | 1 | 5 |
| `waveapic.dll` | 79 | `429e5b2649a3` | 1 | 82 |
| `wavedevCA1.dll` | 36 | `6a9a6a2219e3` | 1 | 7 |
| `wavedevHF.dll` | 890 | `db6ae7efba47` | 1 | 7 |
| `wavedevRG1.dll` | 36 | `c6524e6c17ef` | 1 | 7 |
| `wavedevRG2.dll` | 36 | `f1aebc1a975b` | 1 | 7 |
| `wavedev_ho.dll` | 34 | `ba6bd093b185` | 1 | 7 |
| `wavedev_usbaudio.dll` | 62 | `a0558e5076cd` | 1 | 10 |
| `waveparser.dll` | 97 | `86d2da7b6c1d` | 3 | 7 |
| `wma9declib.dll` | 103 | `3e246314f04f` | 1 | 6 |
| `wmaProdeclib.dll` | 345 | `d5adfa100be0` | 1 | 7 |
| `wmadecfilter.dll` | 64 | `3990a525fe45` | 2 | 5 |
| `wmaparser.dll` | 94 | `d692f2a08203` | 3 | 7 |

### `platform-lib` — 19

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `NDeviceLib.dll` | 1,891 | `942f7906897a` | 5 | 9449 |
| `NStandardLib.dll` | 260 | `d7b835196928` | 2 | 1266 |
| `NStorageLib.dll` | 390 | `39e5698782ed` | 4 | 968 |
| `NSystemInfoLib.dll` | 117 | `997a9f5506a4` | 1 | 124 |
| `NVS.dll` | 12 | `6bffeb27e243` | 3 | 4 |
| `ndis.dll` | 367 | `5d669484ed79` | 4 | 392 |
| `ndisconfig.exe` | 14 | `997230dc78d4` | 1 | 0 |
| `ndisuio.dll` | 22 | `e4acf05c0b22` | 2 | 9 |
| `netbios.dll` | 48 | `dd69efe16b34` | 4 | 11 |
| `netio.dll` | 220 | `60887112b8f5` | 4 | 308 |
| `netlog.dll` | 29 | `ac6b96b1fdcd` | 2 | 24 |
| `netstat.exe` | 25 | `3b183171be9e` | 3 | 0 |
| `nk.exe` | 196 | `246f13fd7088` | 0 | 0 |
| `normalize.dll` | 27 | `8488b47d6c86` | 1 | 7 |
| `notify.dll` | 20 | `984bbf8e378c` | 1 | 13 |
| `nsi.dll` | 13 | `c086751af8c2` | 1 | 26 |
| `nsiproxy.dll` | 21 | `a6559fd40670` | 3 | 8 |
| `nsisvc.dll` | 22 | `f7cf911b0ba0` | 3 | 7 |
| `nspm.dll` | 18 | `146d1850d830` | 1 | 1 |

### `connectivity` — 18

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `BTCENDIS.dll` | 20 | `24a7a917e2a5` | 2 | 1 |
| `BTSourceFilter.dll` | 68 | `71771efaa747` | 2 | 4 |
| `btapi4.dll` | 154 | `7d380ff6611c` | 1 | 418 |
| `dhcp.dll` | 142 | `e4d56d108df3` | 5 | 10 |
| `dhcpsrv.dll` | 17 | `3c79ec028c38` | 1 | 5 |
| `dhcpv6.dll` | 110 | `d08264c2a09e` | 4 | 6 |
| `dnsapi.dll` | 17 | `81e176c8c3cb` | 1 | 4 |
| `k.dhcpsrv.dll` | 12 | `c72d02441be2` | 1 | 5 |
| `k.dnsapi.dll` | 12 | `46dfc5bcbcef` | 1 | 4 |
| `k.winsock.dll` | 9 | `22524d3ea075` | 2 | 33 |
| `k.ws2.dll` | 40 | `94f44dccaee9` | 1 | 85 |
| `tcpip.dll` | 1,076 | `486b4249f5fe` | 7 | 12 |
| `tcpipreg.dll` | 36 | `7d4bad66b9cd` | 3 | 2 |
| `winsock.dll` | 14 | `b78630b25c23` | 2 | 33 |
| `ws2.dll` | 42 | `da25a3ecaec3` | 1 | 85 |
| `ws2instl.dll` | 13 | `5665a4dc99b8` | 1 | 3 |
| `ws2k.dll` | 52 | `374b9dc4fcfe` | 1 | 67 |
| `ws2serv.dll` | 31 | `9d1cbff33509` | 2 | 9 |

### `security` — 15

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `CryptoCellDriver.dll` | 339 | `225ce43e8f93` | 2 | 10 |
| `SecureFileManagerLib.dll` | 50 | `17313bf6315c` | 7 | 25 |
| `crypt32.dll` | 638 | `9454ff5e2f11` | 3 | 141 |
| `k.crypt32.dll` | 617 | `14522df4a138` | 3 | 141 |
| `k.ncrypt.dll` | 182 | `acd3f1807d9b` | 3 | 54 |
| `k.otls.dll` | 96 | `a9078e7512ae` | 1 | 26 |
| `k.schannel.dll` | 161 | `aad3fcbd820b` | 5 | 33 |
| `k.secur32.dll` | 17 | `c1b36b46116c` | 1 | 25 |
| `k.ssllsp.dll` | 33 | `6a975a294532` | 1 | 3 |
| `ncrypt.dll` | 188 | `7b640c67beae` | 3 | 54 |
| `otls.dll` | 98 | `2c4e7d158d14` | 1 | 26 |
| `schannel.dll` | 166 | `6d559cf5bebb` | 5 | 33 |
| `secur32.dll` | 18 | `f83c1f8020a8` | 1 | 25 |
| `ssllsp.dll` | 34 | `bd4928783816` | 1 | 3 |
| `tracert.exe` | 20 | `7b038c556081` | 3 | 0 |

### `graphics` — 12

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `CamEvRecv.exe` | 56 | `2d50823fc647` | 7 | 20 |
| `DDI_RGX.dll` | 528 | `5f719c69306f` | 2 | 1 |
| `DTDVideoRenderer.dll` | 136 | `0b95cf35ef88` | 5 | 5 |
| `GraphicsLib.dll` | 1,086 | `3929d8724e87` | 8 | 2374 |
| `MON.dll` | 86 | `a20e99f16c52` | 1 | 10 |
| `ddi_nop.dll` | 171 | `97f0f113fa19` | 1 | 1 |
| `libGLESv2.dll` | 604 | `0c39217b88a2` | 4 | 284 |
| `libegl.dll` | 9 | `712c52bc9f87` | 2 | 34 |
| `libimgegl.dll` | 106 | `07bed0fbf00d` | 2 | 52 |
| `libomxr_videoconverter.dll` | 20 | `bc43dbde5e35` | 2 | 11 |
| `wsegl.dll` | 14 | `a3cd5dbeca0e` | 2 | 1 |
| `wsegl_usermem.dll` | 13 | `34b6d5264169` | 2 | 1 |

### `os-core` — 12

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `coredll.dll` | 614 | `44c8e449e0dd` | 0 | 2216 |
| `device.dll` | 12 | `79627b170a9f` | 2 | 1 |
| `devmgr.dll` | 77 | `0e27ebd484f9` | 3 | 2 |
| `filesys.dll` | 331 | `a5c525c1f621` | 2 | 34 |
| `k.coredll.dll` | 520 | `a41b38825479` | 0 | 2214 |
| `msxml3.dll` | 1,023 | `ebc075679830` | 6 | 10 |
| `ole32.dll` | 440 | `621ac59a8567` | 2 | 125 |
| `oleaut32.dll` | 186 | `32f8c0cafc1f` | 3 | 246 |
| `pm.dll` | 97 | `2fdc9023bec1` | 2 | 14 |
| `shell.exe` | 62 | `3282c7e1decc` | 2 | 0 |
| `shellcelog.dll` | 18 | `7ec075ad72d0` | 1 | 13 |
| `udevice.exe` | 26 | `501532ee98e4` | 1 | 0 |

### `storage` — 10

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `DMARDSK.dll` | 17 | `296a2ec3f041` | 1 | 10 |
| `SharedMem.dll` | 12 | `3fb8c8d19649` | 1 | 4 |
| `binfs.dll` | 17 | `3a32c01519db` | 2 | 29 |
| `diskcache.dll` | 22 | `b8c57f4a13dc` | 2 | 9 |
| `exfat.dll` | 89 | `e71e92c6f968` | 2 | 35 |
| `fsdmgr.dll` | 126 | `49240f0636f1` | 1 | 81 |
| `msdmo.dll` | 30 | `0e5baaa5bf5d` | 2 | 19 |
| `ufnDmacLib.dll` | 9 | `d835c2746bdf` | 2 | 14 |
| `usbdisk6.dll` | 26 | `acebffa1aac7` | 2 | 8 |
| `usbmsc.dll` | 26 | `923db46e59b7` | 2 | 10 |

### `ipc-bus` — 8

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `IPILib.dll` | 1,708 | `89b5f19517df` | 3 | 9854 |
| `NEventBaseLib.dll` | 104 | `87fbe4b6feec` | 3 | 464 |
| `NEventWatcher.exe` | 7,156 | `a948c274d567` | 20 | 30 |
| `iccom_if.dll` | 16 | `a138b19e89ac` | 1 | 5 |
| `ipc.dll` | 26 | `629ff5dc9040` | 1 | 11 |
| `ipconfig.exe` | 17 | `c2fc4a7b20cd` | 3 | 0 |
| `ipconfig6.exe` | 21 | `00e424b5a58a` | 3 | 0 |
| `shm.dll` | 33 | `5772b6660886` | 3 | 5 |

### `app-shell` — 6

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `AppLoader.exe` | 23 | `aea301bed313` | 2 | 20 |
| `EBLib.dll` | 1,354 | `b00567e486bf` | 10 | 2283 |
| `HMIManager.exe` | 45,013 | `8efc1d36b344` | 33 | 23 |
| `Startup.exe` | 46 | `91006e1222f4` | 5 | 20 |
| `StartupLib.dll` | 4 | `53e49d394fcd` | 2 | 10 |
| `UICommonLib.dll` | 386 | `48385b703504` | 8 | 1405 |

### `builtin-app` — 6

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `DipoSourceFilter.dll` | 56 | `24209e0c1c86` | 2 | 5 |
| `Navi.exe` | 6 | `33bd1b57810c` | 3 | 20 |
| `Navi_Main.dll` | 35,004 | `73ed4301a836` | 24 | 23 |
| `VrFilter.dll` | 64 | `1c6df4cf7681` | 2 | 35 |
| `iPodAtc.dll` | 22 | `d32e868722c1` | 1 | 10 |
| `iPodAtcWrapper.dll` | 25 | `62ad3202877a` | 1 | 13 |

### `input` — 5

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `NInputMethod.dll` | 149 | `25d9674fbf0c` | 1 | 105 |
| `NInputStrokesLib.dll` | 504 | `3acfa1d1841c` | 1 | 48 |
| `kbdNop.dll` | 28 | `808259979b62` | 1 | 13 |
| `kbdus.dll` | 10 | `269197e1663d` | 1 | 2 |
| `usbehid.dll` | 54 | `509884162401` | 2 | 13 |

### `vehicle` — 2

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `AppSettingLib.dll` | 572 | `4c249034cc6a` | 3 | 2511 |
| `VehicleFunction.exe` | 856 | `3c358afc2246` | 10 | 20 |

### `qt-runtime` — 1

| Module | KiB | sha256¹ | Imports | Exps |
|---|---:|---|---:|---:|
| `QtXMLConfig.dll` | 135 | `c44bfa2f6c84` | 4 | 45 |
