# Module report: `NDeviceLib.dll` (sub-CPU client, `NSubCpu*`)

**Status:** analyzed (interface + transport lane)
**Buckets:** ipc-bus / vehicle-data — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; exports, import table, string sweep 2026-12-28 (wave **W3**).

**Interface reference:** the full export/link surface for `NDeviceLib` (oversized — 8,192 named) is the def-only entry in the [System Interface Reference](../reference/index.md) (`sdk/def/NDeviceLib.def`).

## Role

The M-CPU-side **sub-CPU (SH core) client library** — the layer that actually gets vehicle signals into applications. `VehicleFunction.exe` imports `NSubCpuEventCallback` + `NDeviceLibInitializer`; decoded CAN scalars arrive in VF as **`NSubCpuEvent`s carrying numeric EventIDs**, not as ICCom calls [analysis: import table + class names]. This closes the long-standing "who pumps the SH-core lane?" gap from W2: nothing on the app side imports `iccom_if` — the protocol is wrapped here.

## Exported surface (demangled, grouped) [analysis: export table]

| Class | Members | Reading |
|---|---|---|
| `NSubCpuSystem` | `PowerOn(NSUB_CPU)`, `PowerOff(NSUB_CPU)`, `SendCmd(NSUB_CPU, cmdId, buf, len) → NSUBCPU_SEND_RET`, `SendCmd(cmdId, buf, len)` | control plane: sub-CPU power + numbered command API |
| `NSubCpuCmdEvent` | `Pack(buf,int*)`, `GetPackedSize`, `GetLogData`, `DoAction(NSubCpuEventCallback*)` | outgoing packed command (serialization visible) |
| `NSubCpuEvent` | ctor `(int eventId)`, `DoAction(NEventHandler*)`, **static member `callback` (`NSubCpuEventCallback*`)** | incoming event: numeric ID + process-wide single callback |
| `NSubCpuEventCallback` | virtuals (implemented by consumers, e.g. VF) | sink interface |
| `NSubCpuHandlerProxy` | log string `NSubCpuHandlerProxy::UnKnown EventID` | dispatcher thread (`NSubCpuHandler`) fanning EventsIDs to handlers |
| `NDsrcLpcpConnectEvent` | `Pack`, `DoAction(NDsrcEventCallback*)`, `Initialize(K)` | **LPC transport connect event** — ties the lane to the `lpcd` driver |

`NSubCpuEvent` derives from the NEvent family (`DoAction(NEventHandler*)`), and NDeviceLib links `NEventBaseLib` (33 imports) — sub-CPU messages are *injected onto the normal NEvent bus* [analysis].

## Transport lane (how bytes reach the SH core)

Static chain, each edge proven [analysis]:

```
app (VF, NEventWatcher) ← NSubCpuEvent (NEvent bus, EventID space)
   ← NSubCpuHandler thread inside the app process
   ← LPC transport — lpcrt.dll is the only module naming the LPC1: stream device
   ← lpcd.dll (stream driver: LPC_Init/Open/IOControl/Read/Write)
   ← LoadLibrary("iccom_if.dll")  [string inside lpcd.dll]
   ← CPM1: (cpucom.dll kernel driver) ← SH core
```

- **`lpcd.dll`** (present in SWDL bank): CE stream-driver entry-point set + the `iccom_if.dll` string — it *dynamically loads* the ICCom user API [analysis]. **`lpcrt.dll`** (both banks): the runtime that names `LPC1:` [analysis].
- `NDeviceLib` carries a **`PhysicalMemory.dll`** name string but no static import → candidate dynamic mapping of the RTDS shared aperture for bulk data (open, runtime-checkable) [analysis]. A second consumer of [PhysicalMemory](PhysicalMemory.md) to watch.
- **RESOLVED 2026-12-28 (W4) — the host process names its lanes.** `NEventWatcher.exe` — the process that *hosts* the `NSubCpuHandler` thread — carries the device strings this library lacks: UTF-16 blocks `I2CCMDRCVEVNT`+`SUB1:`+`ComThread_01`, `USBCMDRCVEVNT`+`SUB2:`+`ComThread_02`, plus `IPC1:` (`ComThread_03/04`) and an LVDS thread class (`NSubCpuDeviceLvds`), and the receive event name `NSUBCPU_RCV_EVENT_NAME_2` = the `EVENT_NAME_2` from the W3 census. `SUB2:` matches `Drivers\BuiltIn\SUBCPU_SCIF` (`Prefix=SUB`, `Index=2`) in the [driver registry](driver-registry.md) — the registry entry, the device open and the handler all line up [analysis: [NEventWatcher report](NEventWatcher.md); independent re-grep 2026-12-28].
- Residual (runtime): which lane carries which payloads (vehicle signals vs the I2C/USB-named command paths vs `IPC1:`/LVDS), and whether `lpcrt`/`LPC1:` is a parallel path or legacy; `CreateFile("SUB2:")` handle snapshot in the probe trip settles it. `NDeviceLib` itself still has no static import or device literal — the device opens live in the *consumer's* handler code, which is consistent with the report.

## Consumers [analysis: import graph]

`VehicleFunction.exe` (vehicle signals) and `NEventWatcher.exe` — with **2,274 imports the dominant consumer**: the M-CPU device-handler host that opens ~25 stream devices (incl. the `SUB<n>:` lanes) and republishes everything as NDeviceLib events; report: [NEventWatcher](NEventWatcher.md). (Correction, same pass: NEventWatcher contains **no WLAN stack** — "Melco" here is BT stack + speech codec only; Wi-Fi lives elsewhere, cf. [Connectivity](../connectivity.md).)

## Homebrew notes

An app can create its own `NSubCpuEventCallback`-derived sink via this DLL — the SH-core event feed is not gated to Volvo processes (no ACLs anywhere on this lane, cf. [Security](../security.md#process-level-access)) — but the EventID semantics are the hard part: undocumented numeric space, same situation as the community RPM table (35-byte message, bytes 5–6 LE ÷2 — [vehicle data](../vehicle-data.md#rpm-claim)). Logging `UnKnown EventID` from `NSubCpuHandlerProxy` in a test app is the cheapest capture route.

## Evidence log

- 2026-12-28 — export/import/string analysis; chain closure with `lpcd`/`lpcrt`; `NSubCpuEvent` on NEvent bus; PhysicalMemory candidate.
- 2026-12-28 — (W4) transport gap closed at the M-CPU side via [NEventWatcher](NEventWatcher.md): `SUB1:/SUB2:/IPC1:`+LVDS lanes, `NSUBCPU_RCV_EVENT_NAME_2`, `SUB2:`↔`SUBCPU_SCIF` Index=2; WLAN mislabel corrected.
