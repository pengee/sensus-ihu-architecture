# Connectivity — WLAN, telematics, car-IP, BT, discovery, firewall

Evidence base: IHU 3.2 dump study, 2026-12-28 (wave W5) — pefile import/export census + ASCII/UTF-16LE string sweeps of the APL carves `WLAN.exe` (`805608168bb8`), `Telematics.exe` (`ea5520b14916`), `CommManager.exe` (`1dea7928b3b6`), `BT.exe` (`f86f561bc6bd`), `mdns.exe` (`27c13b1b38d0`), `dnssd.dll` (`a4351e90cf92`), `DipoClient.dll` (`248608365294`), plus ROM modules `EtherControl.dll` (`661395152a8f`), `ufncdcncm.dll` (`82013bda11f0`), `DlnaLib.dll` (`b42a14aa23c0`) and the local driver-registry machine table generated into [driver registry](modules/driver-registry.md). Field anchors: Moonlight-overdrive PoC-0 on the real car [field: 2026-12]; community VCM protocol work linked below. **Status: architecture traced and byte-verified; enforcement verdicts marked.** Complements [NEventWatcher dossier](modules/NEventWatcher.md) (device host, BT stack, RAS dials), [APL import map](modules/apl-imports.md), [IPI event catalog](modules/ipi-event-catalog.md), [store & install chain](store-install-chain.md) (WSCF/OTA HTTP).

## TL;DR

- **The M-CPU has no Wi-Fi stack at all** (no radio driver, no sockets in `WLAN.exe`): `WLAN.exe` is a façade that translates `IPI_WLAN` requests into **Telematics ("Telema") commands**; the radio — AP *and* station — lives on the **TEM** (telematics module) and is driven over the SH-core `SUB<n>:` lanes down to a UDP command bus on the car's internal Ethernet [analysis: imports + string sweeps; confirms and deepens the earlier "pure IPI client" finding].
- The IHU's own network face is **wired Ethernet on the R-Car H2**: built-in `ECL`/`EtherControl.dll` registers an NDIS adapter on `R8A7790ETHER`; the car net is the internal **198.18.0.0/16** (VCM `198.18.32.1`, TEM `198.18.48.17`) — the same space the community's VCM Wi-Fi-control protocol targets [analysis + community].
- **`CommManager.exe` is the connection manager and the policy writer**: it owns the `IPI_Communicator` domain (Internet Access Point profiles, GPCS provider catalogs, `ConnectInternet`, route add/delete), embeds SQLite, provisions certificates (`spacert.pfx` → `PFXImportCertStore`), terminates Schannel TLS client sessions, resolves DNS directly (`DnsQuery_W`), and installs the platform's **named WFP firewall policy — 70 `CommFW` filter names, default-deny with a per-peer/per-port allowlist** (a *second* filter-engine client besides [NEventWatcher](modules/NEventWatcher.md), which manages provider-context filters).
- **Bluetooth is split**: `BT.exe` = IPI-facing manager (`IPI_BT` façade + `NBTManagerSystem` client + SIM-Access accessory manager); the actual stack, HCI devices and `BTCENDIS1` PAN adapter belong to `NEventWatcher.exe` — [dossier](modules/NEventWatcher.md), not duplicated here.
- **USB networking is statically viable in both directions**: host-side `usbecm`/`usbncm`/`usbacm_rndis` class drivers are registered, and a fully configured **CDC-NCM USB *device-mode* gadget** (`ufncdcncm.dll`, `FNCM1:`, virtual adapter `FNCMVA1` watched by a dedicated NEventWatcher thread) is present in ROM. Activation mechanism resolved in W6 (`URS1:` role-switch ioctl, CarPlay-triggered — [USB stack](usb-stack.md)); zero-code reachability remains open (OQ21/OQ40) [analysis].
- Firewall **enforcement**: full WFP stack present but **factory store empty** ([bfe](modules/bfe.md)); the one default-deny baseline (`CommFW`) is a runtime install by CommManager with undecidable interface binding → live `FwpmFilterEnum0` dump is the one remaining test ([§firewall](#firewall-reality)).

## Map

```mermaid
flowchart LR
    subgraph M-CPU["M-CPU (WEC7 on R-Car H2)"]
        HMI["Qt/HMI apps"]
        WLANX["WLAN.exe<br/>IPI_WLAN façade + service sequencer"]
        TELEM["Telematics.exe<br/>TELEMATICS ExtIF + Telem cmd codec"]
        COMM["CommManager.exe<br/>Communicator: IAP store · TLS · DNS · routes · WFP policy"]
        NEW["NEventWatcher.exe<br/>BT stack · RAS dials · BTCENDIS1 · FNCMVA1"]
        MDNS["mdns.exe + dnssd<br/>Apple Bonjour"]
        DIPO["DiPO/DipoClient<br/>AirPlay/CarPlay receiver"]
        DLNA["DLNA.exe (UPnP/SSDP)"]
        ECL["ECL / EtherControl.dll<br/>R8A7790ETHER NDIS adapter"]
    end
    subgraph CAR["Car net — Ethernet STP, 198.18.0.0/16"]
        VCM["VCM 198.18.32.1<br/>Wi-Fi control gateway"]
        TEM["TEM 198.18.48.17<br/>PSIM modem + WLAN radio"]
        TVM["TVM / AGU (media peers)"]
    end
    PHONE["Phone: BT PAN/DUN · USB tether (RNDIS) · Wi-Fi client"]
    HMI -->|"IPI_WLAN requests"| WLANX
    WLANX -->|"RequestTelematicsCommand (IPI Unknown)"| TELEM
    TELEM -->|"SendSubCpuCmd → SUB lanes → SH side"| TEM
    TEM -.->|"TELEMNotifyCommand* (WLAN/PSIM status)"| WLANX
    TELEM -->|"ConnectInternet@IPI_Communicator"| COMM
    COMM -->|"NInternetConnectSystem (NDeviceLib)"| NEW
    NEW -->|"RAS: USB modem · CDC-ACM · BT DUN · VPN dial"| PHONE
    COMM -->|"UDP 50000-50001 (IPCommandBus) · TCP/UDP allows"| ECL
    ECL --- CAR
    MDNS --- DIPO
    MDNS --- DLNA
```

## WLAN.exe — façade for a TEM-hosted radio {#wlan}

Carve `fatout/WLAN.exe` (506,368 B, sha256-12 `805608168bb8`). Imports (9 DLLs, no `WS2`/`WINSOCK`, no device-path strings — the "no sockets, no radio driver" claim re-verified [analysis]): `IPILib:134`, `UICommonLib:108`, `NStandardLib:60`, `COREDLL:26`, `NEventBaseLib:21`, `EBLib:20`, `AppSettingLib:19`, `NDeviceLib:12`, `NStorageLib:4`.

**Receives** (`IPI_WLANRequestEventReceiver` + `IPI_TelematicsReplyEventReceiver` + `IPI_BTReplyEventReceiver`): the `IPI_WLAN` request set (AP mode/SSID/password/status-settings/frequency-band, STA status/connect/disconnect/remembered-networks/forget, workshop-WLAN, PSIM, diag — catalog [§WLAN](modules/ipi-event-catalog.md)), 11 `TELEMNotifyCommand*` reply events (WLANMode/ChannelFreqInfo/APConnDev/STAConnect/STAStatus/WorkshopWlanDetected/ConnectWorkshopWlan, ConnectivityStatus, DownloadStatus, IPactivity, RemoteDiagnosticLink/Info, J2534/DoIP state, TextFromOperatorToUser), and BT events used only for coexistence — its BT send is literally `RequestAvoidInterference@IPI_BT`, and it instantiates `NBTManagerSystem` for `GetAFHChannelInfo` (Adaptive-Frequency-Hopping map) [analysis].

**Sends**: 16 `Subscribe/Unsubscribe` topic pairs on `IPI_Telematics` (WLANMode, WLANChannelFreqInfo, WLANAPConnDev, WLANSTAConnect/STAStatus, WorkshopWlanDetected, ConnectWorkshopWlan, PSIM State/SignalStrength/ConnectionStatus/RegisterState/USSD/PhoneOperationMode/NetworkConfiguration/NetworkOperatorCommand, CurrentInternetSource), `RequestTelematicsCommand@IPI_Unknown`, `ReplyDiagCommandFromWLAN@IPI_Diag`, HMI init/shutdown notices [analysis].

**Internals** — a sequencer, not a driver: `WlanServiceManager` with per-function services `WlanApService`/`StaService`/`BtService`/`PsimService`/`DiagService` (`WlanServiceManager::OnWlanApServiceResult`, `…OnWlanBtServiceResult` @ 0x4e138/0x4e228); its own methods are the ExtIF surface (`ExternalInterface::SetWlanStaConnect` @ 0x4c0fc etc.). Config comes from APS shared memory: `GetWiFiFunctionalityControl` (car **and** local getters), `GetWiFiFrequencyBand`, `GetConnectivity`, `GetWLANWorkshopMode`, `GetDACMode`, `GetTOffer{Auto,SemiAuto}Connect`, `GetNMaxRepeatedReject`/`GetTMaxRepeatedReject` (reject-loop reconnect policy), `GetTelematicModule`, `GetSimCardForConnectivity` [analysis: AppSettingLib imports].

**Association flow (proven direction):** every radio operation leaves as a Telema command and returns as a logged `Telema->WLAN` response — 46 occurrences of that tag; e.g. request `Request event of Sta connect ssid[%.*S] password[%.*S]` (0x49c38) → response `Sta connect response event of Telema->WLAN current Ssid[%.*S] WLAN Connect Status[%d]` (0x487d8); AP settings round-trip through `Ap status settings response event of Telema->WLAN DeviceListNo[%d] SSID[%.*S] Password[%.*S] UsedFrequencyBand[%d] APCurrentStatus[%d]` (0x48970). Nothing is associated locally: with zero 802.11 drivers across the 407-module bank [analysis: moonlight-ihu-feasibility §8] and zero sockets here, **the AP/station are TEM-side features** [proven to the M-CPU boundary; TEM-internal behavior inferred].

**Workshop & secure areas:** the workshop lane is first-class — `Notify WorkshopWLANDetectedEvent Telema->WLAN` (0x49058), `Notify ConnectWorkshopWLANEvent Telema->WLAN` (0x49104), `EventHandler::OnNotifyWlanWorkshopDaCMode` (0x49d10) — gated by the PIN gate `Wlan Access Right Pin Code event of Telema->WLAN Param [%d]` (0x48c0c) and APS `GetWLANWorkshopMode`/`GetDACMode`. `UI_WLAN_SECURE` (UTF-16, 1×, 0x4cef8) is referenced by name — the NOR area that is mapped but never dumped ([OQ14](open-questions.md)); its log sibling is `UI_WLAN.LOG` (0x572b0) [analysis]. The PSIM PIN/PUK surface passes through the same process (`Psim State event of PsimStatus[%d] simID[%.*S] Pintrial [%d] Puktrial[%d]`, 0x485d0). Third-party AP enable remains a runtime question (OQ19) — no local privilege gate exists beyond bus addressing; APS flags gate feature visibility.

## Telematics.exe + PSIM — the TEM command bus {#telematics}

`Telematics.exe` (1.86 MB, `ea5520b14916`) owns `IPI_TelematicsExtIF` (catalog [§TELEMATICS](modules/ipi-event-catalog.md): senders `CommandResult`/`NotifyCommand`, 27 notify events). It is the **Telem service**: source tree `C:\SPAIHU\M-CPU\Telematics\src\TelemService\Base\CmdAnalyze\…`, with a command codec (`Telem_AbstructCmd.cpp`) and a **62-file client-command / 24-file server-command catalog** recovered from embedded PDB paths [analysis]. Highlights of the command surface:

| Direction | Commands (from `Telem_ClientCmd*`/`Telem_ServerCmd*` path strings) |
|---|---|
| M-CPU → TEM (client) | `PSIMConnect`, `PSIMState/RegisterState/SignalStrength/ConnectionStatus/Ussd/NetworkConfiguration/NetworkOperatorCommand/DataCounter/EnterCode/Security…`, `CallHandling`, `WLANMode/APSSID/APPasswd/APStatusSettings/APConnDev/STAConnect/STADisconnect/STAStatus/…`, `ConnectWorkshopWlan`, `AccessRightPinCode`, `DownloadSoftware/CancelDownload/DownloadStatus/DeletedSoftware`, `EcallSettings`, `RemoteDiagnosticLink/Info`, `CurrentJ2534Session`-adjacent ops, `FactoryDefaultRestore`, `GNSSPositionData(Accuracy)`, `ServiceActivation/Booking`, `SubscriptionActivation`, `TelematicSettings`, `TEMIdentification` |
| TEM → M-CPU (server) | `TextMessage`, `PSIMMessage`, `TextFromUserToOperator`, `InternetGateway`, `DHCPDNSOption`, `InternetSourceCtrlBT/USB`, `RequestRemoteDiagnostics/AbortRemoteDiagnostics`, `RequestUserAuthentication`, `DeviceInstall`, `SoHPackageUploaded`-replies (`SoHWarning`), `SendToCar`, `ClimateTimers`, `LocalStorage`, `PremiumAudio`, `TunerFrequencies`, `UpdateDaCMode`, `UserPrivacySettings`, `IHUSystemInfo`, `IPActivity`, `DeadReckonedPosition`, `RouteDetailsForPrediction`, `GenericSettingSynch`, `ClimateTimers` |

**Transport:** `SendSubCpuCmd` — `DataManagerTelem::SendSubCpuCmd(m_pExtInterface)` (0x110998) rides `NSubCpuSystem` (`SUB1:/SUB2:` lanes, [NEventWatcher](modules/NEventWatcher.md#device-handle-map-stream-devices-this-process-opens)/[NDeviceLib](modules/NDeviceLib.md)) to the SH side, which reaches the TEM over the car Ethernet: the companion config `SD2\APL\RES\Telematics\IPCommandBus.ini` (UTF-16 ref @ 0x130e08; also referenced by CommManager) fixes `IPAddressTEM=198.18.48.17`, `IPAddressVCM=198.18.32.1`, broadcast `198.18.255.255`, and a per-opcode **WFA/WFR** (wait-for-ACK / wait-for-response) timeout+retry table (`defaultTimeoutWFR0x030F=5800`, `numberOfRetriesWFA=7`, …) — i.e. the TEM protocol is a request/ACK/response bus over UDP with 2-byte opcodes [analysis: config + `sendto`/`recvfrom`-only Winsock import set; no `connect`/`listen` — UDP-only, proven].

**Internet dialing is delegated:** `ConnectInternet(J, name, IPI_COM_DEV_TYPE, H, IPI_COM_TNL_TYPE)` / `DisconnectInternet` on `IPI_Communicator` (§next) — Telematics never opens RAS itself; the five RAS devices and `NInternetConnectHandler` live in [NEventWatcher](modules/NEventWatcher.md) [analysis]. Diag relay: `ReplyDiagCommandFromTelematics@IPI_Diag` (peer relays: `…FromWLAN`, `…FromBT` — three diag-command relays, one per domain; W7 cross-tie to DoIP/J2534 server commands above).

**SPA payload templates:** the carved `*_template.xml` family (`login_template.xml`, `bookings_template.xml`, … 19 files, 13–45 B) are **empty-root XML skeletons** (`<bookings>\n</bookings>`) — scaffolds the SPA web-service client fills for notifications/messages; they belong to the WSCF/WinINet lane documented in [store & install chain](store-install-chain.md#the-installer-arbiter-otamanagerexe-proven) (`MSG_CONFIG.ini ssl=0` context) [analysis].

## CommManager.exe — the Communicator: profiles, certs, TLS, DNS, routes, WFP {#commmanager}

`CommManager.exe` (1.26 MB, `1dea7928b3b6`) owns `IPI_CommunicatorExtIF` — the domain whose full sender surface (catalog [§COMMUNICATION](modules/ipi-event-catalog.md)) includes `ConnectInternet`/`DisconnectInternet`, `GetIapList`/`GetIapInfo`/`ChangeSelectIap`/`ChangeIapPriorities` (**IAP = Internet Access Point** profile store), `GetGpcsCountryList`/`GetGpcsProvider*` (cellular provider catalogs), `AddRouting`/`DeleteRouting`, `NotifyUpdateCertificate`, `NotifyIPNetworkStatus`, `NotifyDataDeviceInfo`. Import census (17 DLLs) [analysis: pefile]:

| Group | Imports | Reading |
|---|---|---|
| Sockets | `WINSOCK:18` (`socket/bind/listen/accept/connect/send/recv`), `WS2:13` (`getaddrinfo`, `getnameinfo`, `WSAEventSelect`) | own **passive TCP server** (listener port not found as a static string — parameterized) + full name resolution [port owners open] |
| DNS/routing | `DNSAPI:2` (`DnsQuery_W`, `DnsRecordListFree`); `iphlpapi:9` — `CreateIpForwardEntry`, `GetIpForwardTable`, `DeleteIpForwardEntry`, `IpRenewAddress`, `IpReleaseAddress`, `SetIpStatisticsEx`, `GetAdaptersAddresses` | resolves directly, **installs IP routes**, drives DHCP |
| TLS | `Secur32:9` — `AcquireCredentialsHandleW`, `InitializeSecurityContextW`, `EncryptMessage`, `DecryptMessage`, `ApplyControlToken` | Schannel **client-side TLS** terminator in-process |
| Certs | `CRYPT32:9` — `PFXImportCertStore`, `CertAddCertificateContextToStore`, `CertOpenStore`, `CertFindExtension`, `CertEnumCertificatesInStore` | provisions PFX client certs; data files `spacert.pfx` and `spadata.dat` (UTF-16 @ 0xd9424/0xd92dc, 1× each); `SPCertInfo` RTTI class; broadcasts `IPI_CommunicatorExtIF::NotifyUpdateCertificate`; audit-logs each issuance via `AuditLogLib`'s `AUL_ResultCertSender` (5 imports). Inferred: service-provider client-certificate provisioning for the SPA lane (cf. [store chain](store-install-chain.md) crypto-catalog) |
| **Firewall** | `fwpuclnt:11` — `FwpmEngineOpen0/Close0`, `FwpmTransactionBegin0/Commit0/Abort0`, `FwpmSubLayerAdd0`, `FwpmSubLayerDeleteByKey0`, `FwpmCalloutAdd0`, `FwpmCalloutDeleteByKey0`, `FwpmFilterAdd0`, `FwpmFilterDeleteById0` | **yes — CommManager installs firewall filters: exactly 11 `Fwpm*` imports**, and it goes further than [NEventWatcher](modules/NEventWatcher.md) (16 imports incl. provider contexts, zero callouts): sublayer + **callout** + filter CRUD. Second filter-engine client proven |
| Internet sources | RTTI `PANProfile@COMMMANAGER` + state machine `State{Non,Connect,Connecting,Disconnect,DisconnectingWaitRE}`; `DM_InetLinkUSBTethering*` state machine (`.…StateInternetConnected` etc.); `BTCENDIS1` (UTF-16 @ 0xd06cc); `RequestDataProfileConnect@IPI_BT` | BT **PAN** and phone **USB tethering** (via `usbacm_rndis` host driver) are managed here as internet links, dialed via the BT façade |
| State store | embedded SQLite3 (full amalgamation strings) | IAP/provider/cert persistent store |

**The firewall ruleset is embedded as strings — 70 `CommFW` filter names + 3 interface names (UTF-16).** Shape (full list at 0xda000–0xdcd00 in `1dea7928b3b6`) [analysis]:

- **Default-deny base**: `CommFW Block ALE_AUTH_CONNECT_V4 All`, `Block ALE_AUTH_RECV_ACCEPT_V4 All` (and V6 twins), `Block INBOUND_TRANSPORT_V4/V6_DISCARD TcpRst`, `Block INBOUND_TRANSPORT_V4 Class D`/`Class E` (multicast/reserved), ICMP-error blocks, `Block OUTBOUND/INBOUND_IPPACKET_V6 All` (v6 closed by default, with v6 allow variants swapped in per state).
- **Named permits**: DHCP pair (`Permit …DHCP` + a `Block …DHCP` twin = enabled/disabled states; parameter chips `Remote Port 67`/`Local Port 68`); `Allow INBOUND_TRANSPORT Broadcast 255.255.255.255`; SSL proxy pair; egress to services: `Permit ALE_AUTH_CONNECT_V4(BT/USB/Ethernet STP) To Ext Server TCP n` and `To SSL Server TCP SSL` — **outbound internet permits are TCP-specific**; internal-vehicle allowlist on interface `Interface Ethernet STP`: To/From **VCM** UDP+TCP 50000-50001, **TCP/UDP 53 (DNS→VCM)**, TCP 13400, inbound 445; To/From **TEM** 50000-50001, UDP 50010-50013, inbound 445; `To Broadcast UDP 50000` + `From VCMBroadcast`; **DIM** via `Permit ALE_AUTH_CONNECT_V4(APIX/Ethernet STP) To DIM TCP 50000`; SSDP to/from 239.255.255.250:1900 incl. `From TVM/AGU UDP 1900`; TVM/AGU TCP 51844/80/49999 egress, 5120 inbound; `To Test device TCP 6950/6955`.
- Interfaces named in the policy: `Interface Ethernet STP`, `Interface(BT/USB/Ethernet)`, `Interface(USB)` — the phone-side WLAN interface has **no entry**, consistent with the radio being TEM-hosted; whether VCM-AP traffic is policed here or only on the TEM is exactly the enforcement question (§firewall) [analysis; inferred].

## Car-IP: R-Car Ethernet on shielded twisted pair {#car-ip}

The `ECL` built-in (driver-registry row [`BuiltIn\ECL`, `Dll=EtherControl.dll`, `Order=8`](modules/driver-registry.md)) is the M-CPU's physical network face: `EtherControl.dll` imports `NdisRegisterAdapter` and binds the R-Car H2 on-chip controller — strings `R8A7790ETHER`/`R8A7790ETHER1` (UTF-16), `ECL_ETHER_CONTROL: load felic and MEP`, `ECL_ETHER_CONTROL UP/DOWN`, D0/D4 power states [analysis]. The `CommFW` interface label "Ethernet **STP**" (shielded twisted pair — single-pair automotive Ethernet) matches. On that link sit, per the WFP names and `IPCommandBus.ini`: VCM (`198.18.32.1` — Wi-Fi-config gateway, cf. [vcm-simulator](https://github.com/sls13n/vcm-simulator): its UDP 50000 toward that exact address is the permitted `To VCM UDP 50000-50001`), TEM (`198.18.48.17`), DIM (via the APIX/Ethernet hybrid), TVM and AGU (media-side peers, roles [open]), and the HFDebugIF service-tool endpoint `198.18.34.1` noted in [apl-imports](modules/apl-imports.md). The whole car-IP space is 198.18.0.0/16 (RFC 2544 benchmark range, used non-routably by the platform) [analysis]. **Consequence:** homebrew on the M-CPU reaches VCM/TEM directly with UDP/TCP sockets subject only to the CommFW policy above — no Wi-Fi stack needed for vehicle-side service experiments [proven: drivers + policy; runtime untested].

## Bluetooth split — façade vs stack {#bluetooth}

- **`BT.exe`** (1.62 MB, `f86f561bc6bd`) owns `IPI_BTExtIF`; imports `IPILib:210`, `NDeviceLib:87` (the whole `NBTManagerSystem` control API — `Inquiry`, `RequestPairing`, `SDPSearch`, `SCOConnect`, `SetLinkkey`, `SetIOCapability`/SSP, `SetAFHChannelInfo`, `SetPbapAuth`…), `APDManagerLib:36` (`NAPDMSystem` — SIM Access Profile device manager: `ConnectSAPDevice`, `AuthorizeSAPDevice`, PIN entry, ringtone push), `StartupLib:4`; no `BTAPI4`, no sockets. Sends AA pairing handoff notices (`NotifyBluetoothPairingReady@IPI_AndroidAuto` 0x11b393) and `ReplyDiagCommandFromBT@IPI_Diag` [analysis].
- **`NEventWatcher.exe`** = stack + devices: sole `BTAPI4` client, `XBC1:/BTA4:/RFT1:`, runtime-`ActivateDevice`d `BT_DUN`, NDIS-PAN adapter **`BTCENDIS1`** monitor — see [dossier](modules/NEventWatcher.md); not duplicated.
- **Data profiles**: CommManager's `PANProfile`/tethering state machines request links via `RequestDataProfileConnect@IPI_BT` → BT.exe → NEventWatcher stack; the `IPI_BT` request set (8 events — pairing, PBAP connect/disconnect, MAP MAS, AVP plug/disconnect, talking-mode, interference) is the sanctioned app surface [analysis + catalog §BT].
- **Homebrew route** (unchanged from the dossier, refined): subscribe `NBT*`/`IPI_BT` events, or issue `IPI_BT` requests — direct `BTAPI4` binding shares the single stack instance; the `BT_DUN` `ActivateDevice()` precedent shows runtime driver activation works [analysis; see [NEventWatcher homebrew notes](modules/NEventWatcher.md#homebrew-notes)].

## Accessory discovery — one responder, two protocols {#discovery}

`mdns.exe` (300,544 B, `27c13b1b38d0`) is Apple's **`mDNSResponder 1.0d1`** (string @ 0x44134): WS2+iphlpapi only, registry `SOFTWARE\Apple Inc.\Bonjour\…`, lifecycle events `KeepAliveBonjourEvent`/`ShutDownBonjourEvent`; `dnssd.dll` (26 KB, 28 exports) is the standard Bonjour client that talks to it [analysis]. The advertiser that matters is the accessory stack: `DipoClient.dll` carries the full Apple service set — `_airplay._tcp`, `_raop._tcp`, `_carplay-ctrl._tcp`, `_hap._tcp` (HomeKit), `_mfi-config._tcp`, `_airport._tcp` (+ `com.apple.airplay.pairing` identity strings) — i.e. the unit presents as a paired AirPlay/CarPlay receiver [analysis; MFi context: [apl-imports DiPO verdict](modules/apl-imports.md)]. **DLNA** runs the separate Intel-style UPnP path: `DLNA.exe` (NDeviceLib:1635, IPILib:655, `DlnaLib:49`) with `DlnaLib.dll` symbols (`void __cdecl UpnpCpHost::SsdpAlive(long,const wchar_t *,const wchar_t *)`) and `DlnaConfig.xml` branding (`MitsubishiServer/1.0`, `DmrModelName SPA_IHU`); SSDP (239.255.255.250:1900) is permitted only on the **car Ethernet** per CommFW — DLNA here is ECU-facing (TVM/AGU/phone-via-VCM), not a home-WLAN feature [analysis; inferred peer set]. **Open:** which interface(s) `mdns.exe` binds and how M-CPU Bonjour advertisements reach a phone attached to the VCM/TEM-hosted AP (responder/proxy on the TEM side, or routable mDNS) — no reflection code found M-CPU-side.

## Firewall reality {#firewall-reality}

Static facts: the WFP engine has **two** client processes — CommManager (named `CommFW` policy: default-deny + callout + sublayer + per-peer allows, §above) and [NEventWatcher](modules/NEventWatcher.md) (`FwpmFilterAdd0`/`FwpmProviderContextAdd0`, 16 imports). Platform posture on paper: TCP egress to named service classes, UDP only to car-net peers/DHCP/broadcast, inbound closed except car-net services, IPv6 largely blocked. Field data point [field: 2026-12 PoC-0]: UDP datagrams from a homebrew app never left the IHU over WLAN while TCP worked (6–8 ms) — **later traced to the host-side network (a PC firewall), not IHU filtering**; IHU-side enforcement therefore remains **formally unproven in either direction**. The embedded CommFW shape is consistent with "no arbitrary UDP egress" but never observed live, and the phone-side WLAN interface isn't addressed by these filters at all. **W5 deep verdict** (full evidence: [bfe](modules/bfe.md) + [fwpuclnt](modules/fwpuclnt.md) dossiers): the stack is genuine end-to-end (`fwpuclnt.dll` = MIDL-RPC client → ncalrpc `BFERpcServer` → `bfe.dll` service, `Drivers\BuiltIn\BFE` Order=37, `RpcServerListen` proven by decompile), **but the factory policy store is empty** — zero filters/providers/sublayers (persistent *and* boot-time), no MPSVC engine, IPsec unconfigured [proven]. **Factory state: non-enforcing.** The one default-deny candidate is this page's `CommFW` set, installed at *runtime* by CommManager via `FwpmFilterAdd0`; its interface binding is not statically decidable — and note the sharp synthesis: a loaded CommFW would reproduce PoC-0's TCP-works/UDP-dies signature *exactly* (outbound internet permits are TCP-only), so "host firewall only" is no longer the sole explanation. One probe trip with `FwpmFilterEnum0` settles both directions [open]. Community state machine for VCM Wi-Fi enable/connect (7-byte header, UDP to 198.18.32.1): [vcm-simulator](https://github.com/sls13n/vcm-simulator) [community] — now mechanically corroborated by the `To VCM UDP 50000-50001` permits and `IPAddressVCM` config.

## USB networking {#usb-networking}

Machine-table facts (from the [driver registry](modules/driver-registry.md) walk; values verified in the local table) [analysis]:

| Driver | Registry position | Mode | Notes |
|---|---|---|---|
| `usbecm.DLL` (CDC-ECM) | `USB\ClientDrivers\USBECM_CLASS` (`Prefix=ECM`, `DeviceArrayIndex=2`) + `LoadClients\Default\Default\2_6\USBECM_CLASS` | **host** | accepts a USB Ethernet peripheral |
| `usbncm.DLL` (CDC-NCM) | `USB\ClientDrivers\USBNCM_CLASS` (`Prefix=NCM`, `DeviceArrayIndex=2`) + `LoadClients\…\2_13\USBNCM_CLASS` | **host** | same, NCM variant |
| `usbacm_rndis.dll` (RNDIS/ACM) | `USB\ClientDrivers\usbacm_rndis` (`Prefix=RND`, FriendlyName "…Remote NDIS usb Host Driver") + class-match `2_2_255`/`224_1_3` | **host** | the phone-tethering lane (`DM_InetLinkUSBTethering`) |
| `ufncdcncm.dll` (USBFN CDC-NCM) | `USB\FunctionDrivers\NCM` — `DeviceName=FNCM1:`, `UsbHostCdcNcmMacAddress`/`VirtualAdapterMacAddress` both provisioned (values in local notes), `MtuSize=8260`, buffer/priority set | **device (gadget)** | ROM present (`82013bda11f0`); `asyncmac.dll` + `ufnex.dll` + `ufnipod.dll` alongside |

The gadget is not dead weight: NEventWatcher contains `NIPNetworkUsbCdcNcmEventWaitThread`, `USBFN_NCM_DEVICE_ATTACH_EVENT`/`…DETACH_EVENT` and the gadget's virtual adapter name `FNCMVA1` (all UTF-16, 1× each, ~0x5803xx) — the platform watches gadget cable state. `ehci.dll` carries `HsUsbFnInterruptEvent` — since **W6**: an *optional* registry value name the EHCI driver would read for a role-switch event, **unset in every factory hive** (0× bank-wide), so it is not the production mechanism. **Static feasibility verdict: both directions are fully provisioned** — (A) plug a USB-ECM/NCM dongle → third host adapter on the car's USB port; (B) flip a port to function mode → the IHU appears as a CDC-NCM NIC to a PC. The W6 [USB stack](usb-stack.md) answer for OQ21's first half: role switching is a software feature via `IOCTL_URS_SWITCH_CONTROLLER_TO_FUNCTION` on the dedicated `URS1:` driver (`USBHostFuncSw.dll`), and its only production consumers are `usbehid.dll` (`iPod_RoleSwitch`, CarPlay-gated) and `ufnipod.dll` — an attached CarPlay-capable iPhone is what flips a port in the field; the NCM gadget itself carries no role-switch code. Remaining: non-CarPlay flips (OQ40) and zero-code reachability of either path — bench experiment, *(runtime)*.

## Homebrew notes

- **Vehicle service access without Wi-Fi:** UDP/TCP to 198.18.x.x rides ECL directly; the CommFW allowlist shows exactly what survives (VCM/TEM ports above) — build experiments inside it or expect WFP drops *(runtime)*.
- **WLAN/PSIM control** from a homebrew app = the same bus any OEM app uses: `IPI_WLAN` requests (or raw `RequestTelematicsCommand`); bus is ACL-free at transport ([Security](security.md#process-level-access)) — authority is application-level (PIN gate, APS flags) [analysis].
- **Do not dial blindly**: `ConnectInternet` will pick a CommManager IAP — internet on this unit means phone tether (USB/BT) or TEM modem; a homebrew app must not assume WLAN egress exists from the M-CPU at all [analysis].
- The cyclic log `UI_WLAN.LOG` (WLAN.exe) plus the `LS_*` logs in NEventWatcher are the ready-made traces for association/PSIM debugging at runtime.

## Corrections & refinements forced by this pass

- The seed's firewall paragraph stated the UDP drop as platform behavior; the field result was subsequently attributed to the host firewall — corrected in §firewall-reality (enforcement unproven both ways, verdict pending).
- `WLAN.exe` is not merely a "Wi-Fi connectivity manager" in-process: it hosts **no radio logic whatsoever**; it is the M-CPU façade whose every action round-trips to the TEM (`Telema->WLAN`), including the softAP. Refines the [APL page row](apl-partition.md).
- **Two** WFP filter-engine clients exist (CommManager *and* NEventWatcher) — the NEventWatcher dossier's "the network-policy owner of the IHU is this process" needs the qualifier "provider-context filters; named `CommFW` policy is CommManager's" → suggested edit in [NEventWatcher](modules/NEventWatcher.md#bluetooth-media-connectivity-flows).
- `Communication.exe` (distinct from CommManager, as [apl-imports](modules/apl-imports.md) already notes) shows up in this pass as the owner of `IPI_CommunicationExtIF` with emergency-call/SAP HMI structures (`sEmergencyCall__PSAPHMIInfo`, `sBTDevice__SAPDeviceInfo` RTTI) — telephony-UI layer, not an accessory hub; accessory duties sit with DiPO/iAP [analysis, light pass — full verdict belongs to a follow-up].

## Open questions

1. Third-party AP enable path (OQ19): bus route exists; APS/PIN gating is app-level — decisive test = bus-only AP-on from a Qt app *(runtime)*.
2. How do M-CPU Bonjour advertisements surface to phones on the VCM/TEM-hosted AP — responder co-location or mDNS proxy on the TEM? *(runtime capture during wireless CarPlay)*
3. CommManager's own TCP listener: which port(s)/callers? (port not static — trace `accept()` at runtime).
4. **RESOLVED (static half) 2026-12-29:** factory store empty, ROM writers permit-only, CommFW is the sole default-deny candidate — per-interface binding + live state now a pure runtime dump ([bfe](modules/bfe.md)/[fwpuclnt](modules/fwpuclnt.md)).
5. TEM command frame: opcode table ↔ `Telem_ClientCmd*` catalog (2-byte IDs `0x0104…0x0B05` in `IPCommandBus.ini` vs the 86 command classes) — static pass on the `Telem_AbstructCmd` codec.
6. TVM / AGU identities and the `PremiumAudio` path behind their ports (51844/49999/5120).

## Evidence log (dated, append-only)

- 2026-12-28 — W5 pass (this page). Import censuses (pefile): WLAN 9 DLLs/no sockets; Telematics 13 (WSCF/WININET/UDP-only Winsock); CommManager 17 (fwpuclnt **11**, crypt32 9, secur32 9, DNSAPI 2, iphlpapi 9, AuditLogLib 5); BT 11 (no BTAPI4/WS2). Byte-grep verification of all quoted strings in the exact carves/modules with counts: `Telema->WLAN` 46×; AP-settings/PIN/workshop/STA-connect logs 1× each; `UI_WLAN_SECURE`/`UI_WLAN.LOG`/RAS-info UTF-16 1× each; IPCommandBus path 1×; `SendSubCpuCmd` 1×; 62+24 `Telem_*Cmd*.cpp`; `CommFW` 70× UTF-16 (+3 interface names; ASCII 0×); `spacert.pfx`/`spadata.dat`/`BTCENDIS1` 1× each UTF-16; tether RTTI 1×; SAP/AA strings 1×; `mDNSResponder 1.0d1` 1×; six `_service._tcp` tokens 1× each in DipoClient; `R8A7790ETHER` 2× UTF-16; `FNCMVA1`/`USBFN_NCM_DEVICE_{ATTACH,DETACH}_EVENT`/`NIPNetworkUsbCdcNcmEventWaitThread` 1× each UTF-16; `UpnpCpHost::SsdpAlive` 1×. Driver-table extraction: usbecm/usbncm/usbacm_rndis host clients + `USB\FunctionDrivers\NCM` gadget (`FNCM1:`) with full value chains. sha256-12 recomputed for all cited binaries (match manifest/local inventory). No raw dumps, keys, MAC values or PII included.
