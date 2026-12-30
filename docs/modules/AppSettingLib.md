# Module report: `AppSettingLib.dll` (APS — settings + vehicle shared memory)

**Status:** analyzed (mechanism + generated field layout)
**Buckets:** ipc-bus / vehicle-data — **Present in:** RAMIMAGE ☑ / SWDL ☑
**Evidence base:** IHU 3.2, RAMIMAGE bank A; IDA 2026-12-28 (image base `0x41F70000`) + capstone generator run (1,130/2,429 accessors parsed) (wave **W3**).

**Interface reference:** the demangled class/method surface is in the [System Interface Reference](../reference/AppSettingLib.md).

## Role

The de-facto C++ API over the **APS (Application Platform Settings) named shared-memory regions** — Volvo's combined settings *and* vehicle-status blackboard. Used by native apps, `VehicleFunction.exe` (as writer), and the **Qt layer** (`QtVictoriaIF.dll`/`IVIExtension.dll` reach the vehicle through here — [ipc-buses L4](../ipc-buses.md)) [analysis].

## Regions

`NProcSharedMemory` names (plain named `CreateFileMappingW`, **no ACL** — [proven in W2](../ipc-buses.md)):
`APS_SharedMemMemory`, `APS_SharedMemMemoryUserData`, `APS_SharedMemMemoryProfileData` (+ `…Sub`, `…SyncObj*` sync-object variants) [analysis: string catalog]. Object offsets below index the payload **after the 4-byte NProcSharedMemory size header**.

## Accessor mechanism (one pattern for 2,429 methods) [analysis: IDA]

Every `Get*`/`Set*` compiles to the same shape:

1. `NProcSyncObject` lock on the region's sync object;
2. `base = *(this+4)` → the mapped payload pointer;
3. field access at a **compile-time constant** `*(T*)(base + OFFSET)` (widths u8/u16/u32; conditional forms like `LDRBNE` common); large offsets split across two `ADD`s (`#0x1000` + `#0xC6`);
4. a `DumpData("<FieldName>")` trace with the field's name string;
5. unlock. Getters returning sub-structures instead do `ADD r0, base, #off` (pointer return).

Verified anchors (IDA): `GetFuel` = `CarConfig`+`0xAFA` (u8) — surrounded by a coherent u8 config struct (`GetEngine` `0xAF9`, `GetFuelTankVolume` `0xB00`, `GetPropulsionType` `0xB02`); `Get/SetTirePressure` = `UserDataPersonalSettings`+`0x10C6` (u8, profile-indexed: `base + profileIdx + const`).

**→ The full generated map: [APS field layout](aps-layout.md)** (`tools/aps_offsets.py`, anchored to the IDA facts above; 1,130 of 2,429 accessors recovered statically, 8 classes; the rest are computed-index or multi-field and need runtime dump).

## Class census (accessor exports) [analysis: export enumeration]

`APS_SharedMemoryCarConfigGetter` (176 recovered fields) · `APS_SharedMemoryLocalConfigGetter` (411 — Volvo-internal compact tags: `GetFuCnsRaw`, `GetDIMONStatus`, `GetLDW/LKAStatus`) · `APS_SharedMemoryUserDataPersonalSettingsGetter` (241) + Setter twins · `APS_UserDataEditor` (the write facade — 233 `Set*` imports pulled by VF alone) · `APS_System`.

## Writers vs readers

- **`VehicleFunction.exe` writes**: 233 `APS_UserDataEditor::Set*` (live mirrors: `SetCurrentFuelConsumption`, `SetAvgFuelConsumption`, `SetTirePressure`, `SetVINCurrent`) — and notably **no fuel-*level* setter exists**: the gauge percentage never lands in APS; it stays on the event path ([vehicle data](../vehicle-data.md)) [analysis].
- **Readers**: Qt tiles, HMI, Navi. Etiquette for homebrew: open by name and **read only** — writers hold no locks you can see mid-update; torn reads possible, corruption is your fault.

## Homebrew notes

The whole region set is one `CreateFileMappingW` + `MapViewOfFile` away — no init calls required, and the offsets above let you print the vehicle config block (VIN-era data: fuel type, tank volume, transmission, driveline) straight out of a test app. This is the fastest useful "read the car" demo on the platform.

## Evidence log

- 2026-12-28 — IDA anchors (`GetFuel`, `Get/SetTirePressure`); capstone generator with anchored validation; setter census from VF import table.
- 2026-12-29 — Generator correction (community issue #2, **daifuku-labs**): the high-part `ADD` matcher only accepted unconditional `add`, so when the null-check folded into conditional execution (`ADDNE R3,R3,#0x11000` then `LDRBNE R2,[R3,#lo]`) the `0x1000`-class high part was dropped — 254 offsets were reported short, incl. all 20 radio `FrequencyStep` fields (e.g. `GetJPFMFrequencyStep` `0xBB7` → `0x11BB7`). Fixed; anchors unchanged, recovered count 1,118 → 1,130.
