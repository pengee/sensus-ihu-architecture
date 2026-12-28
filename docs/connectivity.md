# Connectivity

Evidence base: IHU 3.2 dump study + Moonlight-overdrive field measurements (PoC-0) + community protocol work. **Status: seeded — wave W5.**

## Wi-Fi: controlled from the SH core, not the M-CPU

`WLAN.exe` (in `\SD2\APL`; 512 KiB carve studied with IDA) is a **pure IPI event client** — `IPI_WLANExtIF`, no device paths, no radio driver. The radio stack lives on the co-processor side (`SHCORE` regions, MELCO-family): the full-image scan found **zero 802.11 driver DLLs among the 407 ROM modules** and zero signatures for MTK/BCM/TI/RTL/QCA/Marvell [analysis: moonlight-ihu-feasibility §8].

The AP feature set is first-class in the event surface (strings): SSID/Password/`UsedFrequencyBand`/`APCurrentStatus`, device list, PIN gate (`Wlan Access Right Pin Code`), `ConnectWorkshopWlan`, Telema→WLAN AP events [analysis]. **Open:** a third-party AP-enable path [community question, moonlight doc].

## Firewall reality (measured on car)

PoC-0 (field): **UDP never egresses the unit; TCP works (6–8 ms)** — not a WFP ruleset problem but platform behavior; workarounds via TCP carriers exist (Moonlight-overdrive tunnel). `bfe.dll`/`fwpuclnt.dll` studied; `fwpuclnt` carries a hard-permit flag noted as 8 [field+analysis: moonlight-ihu-feasibility §3.1/§6/§8; IDA DBs exist locally].

## Telematics / PSIM

`IPI_Telematics*` exposes a large command surface: PSIM connection/network/operator/register-state/signal-strength/USSD, download status, WLAN AP connected devices, command-connectivity events (full list in `IPILib.dll` exports) [analysis]. The workshop/telematics path is the carrier link (eSIM/PSIM era: `TELEMNotifyCommand*`).

## Bluetooth

BT modules present (`btapi4.dll` et al. in ROM; BT domains in IPI: ADB phonebook sync, BT player, hands-free). Homebrew relevance: classic-profile access from third-party apps unexplored; BT HID pads ruled out for the gamepad use case while USB HID is file-level feasible (see below) [analysis + memory of prior work]. → W5 dossier.

## VCM (WiFi-config) protocol

Community-documented state machine between VCM and IHU for WiFi enable/connect over UDP toward the 198.18.32.1 gateway; 7-byte message header spec in [vcm-simulator](https://github.com/sls13n/vcm-simulator) [community].

## USB

Host stack in both OS banks: `usbd`, `usbhub` (⇒ external hubs likely enumerate), `usbmsc`/`usbdisk6`, `usbehid.dll` (USB gamepad **file-level feasible** — unlike BT pads), dormant `usbecm`/`usbncm`/`usbacm_rndis` network classes [analysis: bank module set; registration unknown — hives are MIKE-encrypted]. Device-mode / CarPlay-side USB: see [Diagnostics & Updates](diagnostics-updates.md). **Open:** decisive zero-code tests (hub + two sticks; pad during session) — parked.

## Open questions

1. Third-party AP enable path.
2. BT profile access for homebrew apps.
3. `usbecm` route for networking experiments (latch onto W5/W6).
4. Workshop WLAN authentication chain.
