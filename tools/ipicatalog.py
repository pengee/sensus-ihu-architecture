#!/usr/bin/env python3
"""Generate docs/modules/ipi-event-catalog.md — the IPI event-bus catalog.

Reads the export table of IPILib.dll (the IHU's inter-process "IPI" event-bus
library) with pefile, parses the MSVC-mangled names into readable
`Class::Method` / class identifiers, maps classes to domains, and renders a
deterministic markdown catalog (policy: docs/legal.md — export/class names are
interface data; no disassembly).

Usage:
    python tools/ipicatalog.py [path-to-IPILib.dll]

Default DLL path is the analyst's extraction (overridable by argument).
"""
import collections
import datetime
import re
import sys
from pathlib import Path

import pefile

REPO = Path(__file__).resolve().parent.parent
DEFAULT_DLL = Path(
    r"D:\DEV\VS Projects\sensus\ihu-dump-analysis\out\RAMIMAGE\modules\IPILib.dll")
OUT = REPO / "docs" / "modules" / "ipi-event-catalog.md"

# --- name parsing -----------------------------------------------------------
# Class member exports (VC6-era MSVC mangling, WinCE/ARM):
#   ?Method@Class@@<linkage>...      named member function
#   ??0Class@@... / ??1Class@@...    ctor / dtor
#   ??_7Class@@6B... / ??_8...       vftable / vbtable; ??N = operators
# The class token is always the leading `IPI_...` identifier before `@@`.
CLASS_RE = re.compile(r"^(?:\?\?[_A-Za-z0-9]*?|(\?[^@]+)@)(IPI_[A-Za-z0-9_]+)@@(.?)")
# Data exports registering app/domain names: ?IPI_APLNAME_NAVI@@3VNString@@B
APLNAME_RE = re.compile(r"^\?(IPI_APLNAME_[A-Z0-9_]+)@@3VNString@@B$")

# Domain table: longest case-insensitive prefix of the class name after `IPI_`.
# Canonical labels follow the module's own IPI_APLNAME_* registry where one
# exists; DATASERVER, VOICE_VR and CORE are added from the class corpus.
DOMAIN_PREFIXES = [
    ("QTARBITER", "QTARBITER"), ("ANDROIDAUTO", "ANDROIDAUTO"),
    ("RESOURCEMANAGER", "RESOURCE"), ("RESOURCE", "RESOURCE"),
    ("FILECLEANER", "FILE_CLEANER"), ("FILE", "FILE_CLEANER"),
    ("COMMUNICATOR", "COMMUNICATION"), ("COMMUNICATION", "COMMUNICATION"),
    ("COM", "COM"),
    ("TELEMATICS", "TELEMATICS"), ("TELEM", "TELEMATICS"),
    ("IPODPLAYER", "PLAYER"), ("AVPLAYER", "AV"), ("BTAPLAYER", "BT"),
    ("PLAYER", "PLAYER"),
    ("MIRRORLINK", "MIRRORLINK"), ("MIR", "MIRRORLINK"), ("ML", "MIRRORLINK"),
    ("DOCVIEW", "DOCVIEW"), ("DOC", "DOCVIEW"), ("DV", "DOCVIEW"),
    ("DATASERVER", "DATASERVER"), ("DATA", "DATASERVER"),
    ("ADB", "ADB"), ("AMM", "AMM"), ("AV", "AV"), ("BROWSER", "BROWSER"),
    ("BT", "BT"), ("CAMERA", "CAMERA"), ("DFT", "DFT"), ("DIAG", "DIAG"),
    ("DIPO", "DIPO"), ("DIM", "DIM"), ("DLNA", "DLNA"), ("DTS", "DTS"),
    ("DTV", "DTV"), ("FIM", "FIM"), ("HMI", "HMI"), ("ICD", "ICD"),
    ("MAPUPDATE", "MAPUPDATE"), ("MAP", "MAPUPDATE"), ("MISC", "MISC"),
    ("MSG", "MSG"), ("NAVI", "NAVI"), ("OTA", "OTA"), ("RADIO", "RADIO"),
    ("TEL", "TEL"), ("TOM", "TOM"), ("UGW", "UGW"), ("VF", "VF"),
    ("WLAN", "WLAN"), ("VR", "VOICE_VR"), ("VOICE", "VOICE_VR"),
    ("SPEECH", "VOICE_VR"),
]
DOMAIN_PREFIXES = sorted(set(DOMAIN_PREFIXES), key=lambda x: (-len(x[0]), x[0]))
CORE = "CORE"

# MSVC member linkage first char: S = static ("send event" API),
# C = static accessor (singleton GetInstance), U/V/W = virtual (+ thunks).
SENDER_LINKAGE = "S"
STATIC_ACCESSOR_LINKAGE = "C"
VIRTUAL_LINKAGE = set("UVW")

MAX_INTERESTING = 80               # per-domain cap for the Reply/Notify lists


def domain_of(cls):
    body = cls[len("IPI_"):].lower()
    for prefix, domain in DOMAIN_PREFIXES:
        if body.startswith(prefix.lower()):
            return domain
    return CORE


class ClassInfo:
    __slots__ = ("name", "domain", "methods", "senders", "accessors",
                 "virtuals", "handlers", "specials")

    def __init__(self, name):
        self.name = name
        self.domain = domain_of(name)
        self.methods = set()      # readable Class::Method names (overloads deduped)
        self.senders = set()      # linkage S — event-send APIs
        self.accessors = set()    # linkage C — static singleton accessors
        self.virtuals = set()
        self.handlers = set()     # OnIPI_* virtuals on *EventReceiver classes
        self.specials = 0         # ?? ctor/dtor/vftable/operator exports

    @property
    def is_receiver(self):
        return self.name.endswith("EventReceiver")

    @property
    def is_event(self):
        return self.name.endswith("Event") and not self.is_receiver

    @property
    def static_total(self):
        return len(self.senders) + len(self.accessors)

    @property
    def total(self):
        return len(self.methods) + self.specials

    def role(self):
        if self.is_receiver:
            return "receiver"
        if self.is_event:
            return "event"
        if self.static_total:
            return "service/IF"
        return "support"


def parse_exports(path):
    pe = pefile.PE(str(path), fast_load=True, max_symbol_exports=0x100000)
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXPORT']])
    raw = pe.DIRECTORY_ENTRY_EXPORT.symbols
    named = sorted({e.name.decode() for e in raw if e.name})
    ordinal_only = len(raw) - len(named)

    classes = {}
    appnames = []
    unresolved = []
    for n in named:
        m = APLNAME_RE.match(n)
        if m:
            appnames.append(m.group(1)[len("IPI_APLNAME_"):])
            continue
        m = CLASS_RE.match(n)
        if not m:
            unresolved.append(n)
            continue
        method, cls, linkage = m.group(1), m.group(2), m.group(3)
        if method is not None:
            method = method.lstrip("?")          # strip mangling prefix '?'
        ci = classes.setdefault(cls, ClassInfo(cls))
        if method is None:                       # ?? ctor/dtor/vftable/operator
            ci.specials += 1
            continue
        ci.methods.add(method)
        if linkage == SENDER_LINKAGE:
            ci.senders.add(method)
        elif linkage == STATIC_ACCESSOR_LINKAGE:
            ci.accessors.add(method)
        if linkage in VIRTUAL_LINKAGE:
            ci.virtuals.add(method)
            if ci.is_receiver and method.startswith("On"):
                ci.handlers.add(method)
    return classes, appnames, unresolved, len(raw), len(named), ordinal_only


# --- rendering --------------------------------------------------------------

def plural(n, word):
    return "%d %s%s" % (n, word, "" if n == 1 else "es" if word.endswith("s") else "s")


def code(tokens):
    """Inline-code comma list (flow style)."""
    return ", ".join("`%s`" % t for t in tokens) if tokens else "_none_"


def domain_sort_key(d):
    return (d == CORE, d)          # CORE catch-all sorts last


def flow_block(add, heading, items, cap=MAX_INTERESTING):
    if not items:
        return
    shown = items[:cap]
    extra = "" if len(items) <= cap else \
        " _(+%d more — see class table)_" % (len(items) - cap)
    add("")
    add("**%s (%d):** %s%s" % (heading, len(items), code(shown), extra))


def render(classes, appnames, unresolved, n_raw, n_named, n_ordonly, dll, ts):
    by_domain = collections.defaultdict(list)
    for ci in classes.values():
        by_domain[ci.domain].append(ci)
    domains = sorted(by_domain, key=domain_sort_key)

    L = []
    add = L.append
    add("# IPI event catalog")
    add("")
    add('??? warning "Generated file — do not edit by hand"')
    add("    Regenerate: `python tools/ipicatalog.py <path-to-IPILib.dll>` "
        "(`generated %s`)." % ts)
    add("")
    add("Evidence base: RAMIMAGE/modules/IPILib.dll (IHU 3.2), static export "
        "analysis — see [Methodology](../methodology.md).")
    add("")
    add("`IPILib.dll` is the IHU's inter-process event bus: every app talks "
        "over **IPI events**. This catalog reconstructs the bus surface from "
        "the module's export table — MSVC-mangled C++ names rendered as "
        "`Class::Method`; no disassembly is involved.")
    add("")
    add("**How to read it** (from the mangling): *sender (static) functions* "
        "(`Class@@SA…`) are the \"post this event\" APIs, e.g. "
        "`IPI_Navi::NotifyLowFuel`; `OnIPI_…` virtuals are the handler slots "
        "declared on `*EventReceiver` classes; ctor/dtor/vftable exports "
        "(`??…`) are counted per class but not listed by name. Domains follow "
        "the module's own app registry (`IPI_APLNAME_*` data exports — %d "
        "names), plus `DATASERVER`, `VOICE_VR` and a `CORE` catch-all for bus "
        "plumbing and unscoped events." % len(appnames))
    add("")
    add("Parse stats: `%s` export slots — `%d` named (all parsed), `%d` "
        "ordinal-only, mapped to `%d` classes."
        % (dll.name, n_named, n_ordonly, len(classes)))
    add("")

    # --- summary table ---
    add("## Summary")
    add("")
    add("| Domain | Classes | Event classes | Sender (static) fns | Receiver classes |")
    add("|---|---:|---:|---:|---:|")
    tot = [0, 0, 0, 0]
    for d in domains:
        cls_list = by_domain[d]
        ev = sum(1 for c in cls_list if c.is_event)
        sn = sum(len(c.senders) for c in cls_list)
        rc = sum(1 for c in cls_list if c.is_receiver)
        add("| [%s](#%s) | %d | %d | %d | %d |"
            % (d, d.lower(), len(cls_list), ev, sn, rc))
        for i, v in enumerate((len(cls_list), ev, sn, rc)):
            tot[i] += v
    add("| **Total** | **%d** | **%d** | **%d** | **%d** |" % tuple(tot))
    add("")

    # --- per-domain sections ---
    add("## Domains")
    add("")
    for d in domains:
        cls_list = sorted(by_domain[d], key=lambda c: c.name.lower())
        ev = [c for c in cls_list if c.is_event]
        recv = [c for c in cls_list if c.is_receiver]
        senders = sorted("%s::%s" % (c.name, m) for c in cls_list
                         for m in c.senders)
        n_acc = sum(len(c.accessors) for c in cls_list)
        n_virt = sum(len(c.virtuals) for c in cls_list)
        n_spec = sum(c.specials for c in cls_list)
        add("### %s" % d)
        add("")
        add("%s · %s · %s · %s · %s · %s · %s."
            % (plural(len(cls_list), "class"), plural(len(ev), "event class"),
               plural(len(senders), "sender fn"),
               plural(n_acc, "static accessor"),
               plural(len(recv), "receiver class"),
               plural(n_virt, "virtual method"),
               plural(n_spec, "ctor/dtor/vftable export")))
        add("")
        add("**Sender (static) functions:** " + code(senders))
        if recv:
            add("")
            add("**Receiver classes:** " + code(sorted(c.name for c in recv)))
            if any(c.handlers for c in recv):
                add("")
                add("??? info \"Receiver handler slots (`OnIPI_…`)\"")
                for c in sorted(recv, key=lambda c: c.name.lower()):
                    if c.handlers:
                        add("    - `%s` (%d): %s"
                            % (c.name, len(c.handlers), code(sorted(c.handlers))))
        flow_block(add, "Reply event classes",
                   sorted(c.name for c in ev if "Reply" in c.name))
        flow_block(add, "Notify event classes",
                   sorted(c.name for c in ev if "Notify" in c.name))
        add("")
        add("???+ info \"All %d classes in %s\"" % (len(cls_list), d))
        add("")
        add("    | Class | Role | Exports | Senders | Virtual | Ctors/dtors/vftables |")
        add("    |---|---|---:|---:|---:|---:|")
        for c in cls_list:
            add("    | `%s` | %s | %d | %d | %d | %d |"
                % (c.name, c.role(), c.total, len(c.senders),
                   len(c.virtuals), c.specials))
        add("")

    # --- appendix ---
    add("## Appendix")
    add("")
    add("**App-name registry** (`IPI_APLNAME_*` data exports — the module's "
        "own domain catalog): " + code(appnames))
    add("")
    add("**Unparsed export names:** " +
        (code(unresolved) + " _(no readable `Class::Method` form exists — "
         "shown raw)_" if unresolved else "none."))
    add("")
    add("Raw mangled names are intentionally omitted everywhere a readable "
        "`Class::Method` name exists ([Legal & Ethics](../legal.md)).")
    add("")
    return "\n".join(L)


def main():
    dll = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DLL
    if not dll.exists():
        sys.exit("DLL not found: %s" % dll)
    (classes, appnames, unresolved,
     n_raw, n_named, n_ordonly) = parse_exports(dll)
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    text = render(classes, appnames, unresolved, n_raw, n_named, n_ordonly, dll, ts)
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # --- console verification report ---
    by_domain = collections.Counter(ci.domain for ci in classes.values())
    print("DLL:            %s" % dll)
    print("export slots:   %d" % n_raw)
    print("named (parsed): %d" % n_named)
    print("ordinal-only:   %d" % n_ordonly)
    print("unresolved:     %d" % len(unresolved))
    for n in unresolved[:20]:
        print("  UNRESOLVED:", n)
    print("classes:        %d   app-names: %d" % (len(classes), len(appnames)))
    print("domains:        %d" % len(by_domain))
    for d in sorted(by_domain, key=domain_sort_key):
        print("  %-14s %4d" % (d, by_domain[d]))
    send_total = sum(len(c.senders) for c in classes.values())
    acc_total = sum(len(c.accessors) for c in classes.values())
    special_total = sum(c.specials for c in classes.values())
    recv_total = sum(1 for c in classes.values() if c.is_receiver)
    print("senders: %d   accessors: %d   specials: %d   receivers: %d"
          % (send_total, acc_total, special_total, recv_total))
    navi = [c for c in classes.values() if c.domain == "NAVI"]
    print("NAVI::NotifyLowFuel present: %s"
          % any("NotifyLowFuel" in m for c in navi for m in c.senders))


if __name__ == "__main__":
    main()
