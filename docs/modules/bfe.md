# Module dossier: `bfe.dll` (Base Filtering Engine — WFP policy service)

**Status:** analyzed
**Buckets:** connectivity-security — **Present in:** RAMIMAGE ☑ / SWDL ☑ (size-identical bank copies)
**Evidence base:** IHU 3.2, RAMIMAGE bank A · 294,400 B · ARM · 6 exports (service entry points) · pefile census + ASCII/UTF-16 byte sweep + Hex-Rays pass + `default.hv` structural walk, 2026-12-29. WEC2013 Microsoft WFP port (`SYSGEN_NET_WFP`; `files\ceconfig.h`: `CE_MODULES_BFE`/`_FWPUCLNT`/`_IKEEXT`/`_FWPKCLNT` = 1) — service-hosted variant of the desktop BFE, not vendor code.

## Role

The **filtering-policy service** of the IHU: hosts the WFP policy engine in user mode and is the single owner of the persistent filter store. It is a WEC2013 "service DLL" (not an importable library): **zero importers bank-wide** — it is loaded by name from the driver-load table ([driver registry](driver-registry.md): `BuiltIn\BFE`, `Dll=bfe.dll`, `Order=37`, `Keep=1`, `Prefix=BFE`, `Flags=0x12`, `AccountSid=SID_UDEVICE_TCB`, `UserProcGroup=3`), and every client reaches it over RPC — clients `fwpuclnt.dll` (user apps) and `fwpkclnt.dll` (TCP/IP stack side) dial ncalrpc endpoint **`BFERpcServer`**, which this DLL registers and listens on [analysis: decompile]. The kernel-side ALE engine lives in `nk.bin`/`tcpip.dll` (`WfpAle*` internals, `\Device\WfpAle` device strings); BFE drives it through that device plus the `Global\BFE_Notify_Event_` object.

## Export surface (real vs stub)

| Export | Body | Verdict |
|---|---|---|
| `BFE_Init` (0x40372FEC) | opens `Microsoft\WFP\BFE` registry key, registers the 21-entry handler table (descriptor name `BFE`), starts handlers via threadpool | **real** (decompiled) |
| `BFE_Deinit` / `Open` / `Close` / `IOControl` | 0x14 B / 0x8 B ×3, no references | near-empty service plumbing [analysis: function size] |
| `BFE_RegisterService` | `return 1;` | **stub** (decompiled) — registration is not via this legacy entry |

The real work is behind `BFE_Init`: a handler zoo (`BfeRpcHandler`, `BfePersistentPolicyHandler`, `BfeFilterHandler`, `BfeProviderHandler`, `BfeSubLayerHandler`, `BfeCalloutHandler`, `BfeDriverHandler`, `BfeTxnHandler`, `BfeAuthzHandler`, `BfeSessionHandler`… — 21 UTF-16 handler names at 0x362…) whose **RPC handler** start-path reaches `BfeRpcInterfaceCreate` (0x40381638): `RpcServerUseProtseqEpW(L"ncalrpc", 1230, L"BFERpcServer")` → `RpcServerRegisterIf` → `RpcServerListen(1, 1230, TRUE)` — a live listener, endpoint byte-identical to the clients' dial string.

## Policy store — empty in the factory image

Registry walk of `default.hv` (`Drivers\BuiltIn\BFE\Parameters`), structural parse, 2026-12-29 [proven]:

- `Policy` → `PersistentKeyName = "Persistent0"`; store paths in-image: `Drivers\Builtin\BFE\Parameters\Policy` (utf16 ×4), `\Policy\Security`, `\Policy\Options`, `\Policy\BootTime\Filter`; `fwpkclnt.dll` reads the same `Policy` path directly (engine-side load at boot).
- **Children `Policy\Persistent0\{Filter, Provider, SubLayer}` and `Policy\BootTime\Filter` exist but contain no values** — the shipped image has **zero filters, zero providers, zero sublayers**, persistent or boot-time. No deny policy exists anywhere in ROM.
- In-image object-name zoo is *definitions only*: ~48 built-in layers (`ALE Connect v4`, `Datagram Data v6 Discard Layer`…), 9 built-in sublayers (`WFP Built-in Universal Sublayer`…), ~26 built-in callouts (all IPsec/TCP-Chimney/Teredo), providers (`WFP Built-in IKEEXT Provider`), one built-in filter name (`WFP Built-in IKE Exemption Filter` — a *permit*), `Default WinPE Policy`. None blocks traffic.

## Data-flow

- **In:** services host starts `bfe.dll` (the `$services`/`UserProcGroup`/`AccountSid` machinery — `services.exe`/`servicesStart.exe` strings in `nk.bin`); RPC calls from `fwpuclnt.dll` sessions ([fwpuclnt dossier](fwpuclnt.md)) — writers in practice: `NEventWatcher.exe`'s per-connection pinholes and (from the APL partition) `CommManager.exe`'s `CommFW` baseline.
- **Out:** registry persistence (above), `\Device\WfpAle` + `\DosDevices\WfpAle` + `\\.\WfpAle` (utf16 ×31) kernel push, `Global\BFE_Notify_Event_`, `Microsoft\WFP\BFE` trace; IKE coordination via `ikeext.dll` service (`Order=513`, `IKEFlags=64`).

## Verdict (shared with [fwpuclnt dossier](fwpuclnt.md))

**Verdict — enforcing?** The WFP control plane is fully real and consistently wired end-to-end (`fwpuclnt.dll` → ncalrpc `BFERpcServer` → `bfe.dll` service), but the **factory image is non-enforcing**: the policy store ships **empty** (zero filters/providers/sublayers, persistent *and* boot-time), no Windows-Firewall (MPSVC) engine exists anywhere in the bank, and `ikeext.dll`'s IPsec machinery has no policy to install [proven]. Two ROM-side writers exist — `NEventWatcher.exe` (per-connection IP/port *permit* pinholes only) — and beyond the bank, the APL app `CommManager.exe` carries the platform's **only default-deny baseline** (70 `CommFW` filters; [Connectivity §CommManager](../connectivity.md#commmanager)). So the live question is *runtime state*, not ROM content: if CommManager installs CommFW at startup — and whether its `Block … All` ALE filters are interface-scoped to `Ethernet STP` or bind every interface — decides enforcement for third-party traffic [open]. Decisive test: `FwpmFilterEnum0` dump from the probe app (one trip). Note the synthesis with [field: Moonlight Overdrive PoC-0 — TCP egress worked 6–8 ms, UDP never left the car]: a loaded CommFW would reproduce that signature *exactly* (outbound internet permits are TCP-specific), so the earlier attribution "host-side firewall only" is no longer the sole explanation — both remain live until the filter dump [analysis; the PoC-0 network did have a firewall, so neither theory is refuted].

## Open questions

1. **Does BFE actually reach `RpcServerListen` at boot?** Entry has `Keep=1`/`Order=37`/`UserProcGroup=3` (hosted like `IKEEXT`, `NSISVC`), but `Flags=0x12`'s meaning in the WEC2013 services model is undecoded — runtime check: `FwpmEngineOpen0` from a test client (fails only if the listener is absent). Verdict is unaffected either way: with an empty store, running ≠ blocking.
2. `Policy\Security` SDDL default (`BFE_POLICY_KEY_SDDL` resource, S-1-5-112-… template strings) — who can write policy at runtime besides the TCB-account service?
3. If a runtime writer (NEventWatcher pinholes) ever populates `Persistent0`, do filters survive reboot into the engine (`BfePersistentPolicyHandler` load path — not traced)?
4. `\Device\WfpAle` direction: BFE opens `\\.\WfpAle` (client-style) — the creator must be `tcpip.dll`/`netio.dll` in-stack (`WfpAle` ×1 ASCII in `netio.dll`); exact device-creation site not pinned.

## Evidence log (dated, append-only)

- 2026-12-29 — pefile: imports CXPORT(7)/COREDLL(95)/RPCRT4(18, server API set incl. `RpcServerUseProtseqEpW`); exports = service quintet + `BFE_RegisterService`; bank-wide importer sweep: none. IDA (headless, existing `.i64`): decompiled `BFE_Init`, `BFE_RegisterService` (stub), handler-start `sub_403736CC`, `sub_40380AB4`, `BfeRpcInterfaceCreate` (endpoint+listen), `sub_403910E4`. `default.hv` structural walk (maintainer's cell grammar): full `BuiltIn\BFE` subtree incl. **empty** `Policy\Persistent0\{Filter,Provider,SubLayer}` + `Policy\BootTime\Filter`; same pass for `BuiltIn\IKEEXT`. Byte greps (image): `BFERpcServer` utf16=1, `Microsoft\WFP\BFE` utf16=1, `Policy` paths utf16 4/1/1/1, `PersistentKeyName` utf16=1 (`Persistent0` ×2, `Persistent1` ×1), `\\Device\\WfpAle`/`\\DosDevices\\WfpAle`/`\\\\.\\WfpAle` utf16 ×31 each, `WFP0:` utf16=1, `Global\\BFE_Notify_Event_` utf16=1, `Base Firewall Engine API` utf16=1 (interface name — note: *Firewall*, not *Filtering*; the exact string `Base Filtering Engine API` does not exist), `ncalrpc` utf16=32. `nk.bin`: `BFERpcServer`/`IKERpcServer` utf16 ×3 each, `services.exe`/`servicesStart.exe` ascii ×1 each. String seam caution re-applied (see fwpuclnt log).
