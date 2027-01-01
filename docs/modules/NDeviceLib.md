# Module report: `NDeviceLib.dll` (sub-CPU client, `NSubCpu*`)

**Status:** analyzed (interface + transport lane)
**Buckets:** ipc-bus / vehicle-data — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; exports, import table, string sweep 2026-12-28 (wave **W3**).

**Interface reference:** the full export/link surface for `NDeviceLib` (oversized — 9,449 named) is the def-only entry in the [System Interface Reference](../reference/index.md) (`sdk/def/NDeviceLib.def`).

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

## Sub-CPU message framing (2026-12-30)

`NSubCpuCmdEvent` decompiled from both sides (wire ctor `(u8* buf, u32* avail)` and `Pack(buf, max, &written)`) [analysis]:

- Wire message = **28-byte header + payload**; the ctor memcpys the header over the `NEvent` base fields (so the header's dword @12 becomes `GetEventType()`), reads **payload length from header dword @20**, allocates and copies the payload (bounds: needs ≥ 28 supplied, honors `28+len ≤ avail`).
- **Every sub-CPU message rides event id 80** — the `NSubCpuHandler` entry of the bus registry ([NSystemInfoLib § catalog](NSystemInfoLib.md)); per-message identity is a header dword the *consuming app* dispatches on (in VF: the `SubCPUCmd*Handler` family — see [VehicleFunction](VehicleFunction.md)). The default-constructed event (`NSubCpuSystem::SendCmd` path) carries type **320**.
- Delivery into the app: `DoAction(NSubCpuEventCallback*)` → callback **vtable slot [1]**; the callback is a **process-wide singleton** (`NSubCpuEvent::callback` — last constructor wins), set by `NSubCpuEventCallback::NSubCpuEventCallback()`.
- In-process bootstrap (`NDeviceLibInitializer::Initialize`): announces the app on a named wait object built from the module base name + suffix `_StartEvent` (`NProcWaitObject` create+notify), then blocks on the system handshake before instantiating the proxy set — one per device-handler channel; the sub-CPU proxy is `NHandlerProxyBase(L"NSubCpuHandler")` with `SetMaxDataSize(0x1000)` (4 KiB channel cap; the bus's own 1 KiB pack cap still applies per event — larger spills to `NLARGE_SIZE_EVENT_MEM_%d`).
- `NSubCpuSystem::SendCmd(cmdId, buf, len)` wraps a 12-byte envelope `{u32 cmdId, u32 aux, u32 len}` + data and calls the lane object's vtable +8 (mode 1, 4-byte reply, infinite timeout) — the M-CPU→SH command plane.


## Consumers [analysis: import graph]

`VehicleFunction.exe` (vehicle signals) and `NEventWatcher.exe` — with **2,274 imports the dominant consumer**: the M-CPU device-handler host that opens ~25 stream devices (incl. the `SUB<n>:` lanes) and republishes everything as NDeviceLib events; report: [NEventWatcher](NEventWatcher.md). (Correction, same pass: NEventWatcher contains **no WLAN stack** — "Melco" here is BT stack + speech codec only; Wi-Fi lives elsewhere, cf. [Connectivity](../connectivity.md).)

## Homebrew notes

An app can create its own `NSubCpuEventCallback`-derived sink via this DLL — the SH-core event feed is not gated to Volvo processes (no ACLs anywhere on this lane, cf. [Security](../security.md#process-level-access)) — but the per-message id semantics are the hard part: ids arrive in the 28-byte header dword that this library does not enumerate — the bus-side space ([NSystemInfoLib](NSystemInfoLib.md) id 80 + handler proxies) and the header/CAN plane (community message table — [vehicle data](../vehicle-data.md#community-message-table)) are two different numberings. Logging `UnKnown EventID` from `NSubCpuHandlerProxy` in a test app is the cheapest capture route.

## Evidence log

- 2026-12-28 — export/import/string analysis; chain closure with `lpcd`/`lpcrt`; `NSubCpuEvent` on NEvent bus; PhysicalMemory candidate.
- 2026-12-28 — (W4) transport gap closed at the M-CPU side via [NEventWatcher](NEventWatcher.md): `SUB1:/SUB2:/IPC1:`+LVDS lanes, `NSUBCPU_RCV_EVENT_NAME_2`, `SUB2:`↔`SUBCPU_SCIF` Index=2; WLAN mislabel corrected.

- 2026-12-30 — framing decoded from `NSubCpuCmdEvent` (ctor/Pack/GetLogData/DoAction), proxy `NSubCpuHandler` + `_StartEvent` announcement from `NDeviceLibInitializer::Initialize`; envelope shape from the `SendCmd` engine.
- 2026-12-31 — export census corrected (issue #3, credit daifuku-labs): real surface is **9,449 named / 0 ordinal-only** (previously '8,192 + 1,257 ordinal-only' — pefile export-name cap; the 'ordinal-only' were cut names). Def + system-overview regenerated accordingly; class count 1,808 -> 1,865.
- 2026-12-31 - cross-build delta (issue #3 follow-up, credit daifuku-labs): the reporter's two JP bench images export **identical** 9,497-name sets; vs ours +52/-4 (re-verified exactly): + = External Accessory session plane (`NIPodEASessionData/SendData/StatusMessage` + `SendDataParam`, 3 `NIPodEventCallback` virtuals, `NIPodSystemApdh::EASessionSendData`) and `NIPodIAppInfo` `MatchAction`/`SupportsCarPlay` get/set; - = our `NotInstApliSetting` family, absent from their 2020 side already - a **time** delta, not market (corrected 2027-01-01: the Feb-2019 V90 build still has the four names, and this dump's own side B has already dropped them). Name plane only, so treat EA-session availability as build-dependent → [IHU Generations §3.2 cross-build drift](../ihu-generations.md#32-cross-build-drift-2026-12-31-community-bench-cross-check).
- 2027-01-01 - **the dump is two builds (issue #3 follow-up, credit daifuku-labs)**: this report's surface is **side A** (`RAMIMAGE`, PE 2019-02-07, 9,449 named); the co-dumped **`RAMIMAGE2` (side B) is a different build: 9,497 named**, PE 2020-01-27, with the External-Accessory session plane. `sdk/def/` and the system overview are generated from **side A only** - an app linking a side-A-only export such as `NIPodIAppInfo::GetNotInstApliSetting` fails to load on a side-B runtime. Timeline + PartNumber provenance → [IHU Generations §three-build timeline](../ihu-generations.md#the-three-build-name-plane-timeline-2027-01-01).
