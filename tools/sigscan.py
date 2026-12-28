#!/usr/bin/env python3
"""Scan PE modules for vehicle-signal keywords (ASCII + UTF-16LE).

Usage: python sigscan.py DIR-or-FILE [--keywords k1,k2,...] [--show N]
Prints: file<TAB>keyword<TAB>context
"""
import os, re, sys

DEFAULT_KEYWORDS = [
    "RPM", "rpm", "Fuel", "FUEL", "Odometer", "ODOMETER", "TripMeter",
    "Speed", "SPEED", "Engine", "ENGINE", "Coolant", "Battery",
    "Temperature", "TirePressure", "Tire", "Door", "SeatBelt", "Headlight",
    "Wiper", "Gear", "Transmission", "VIN", "mileage", "Mileage",
    "DistanceToEmpty", "Range", "Consumption", "Accelerator", "Brake",
    "ParkingBrake", "Ignition", "Starter", "Alternator", "Oil",
    "Exhaust", "Emission", "NOx", "AdBlue", "DpfFilter", "Glow",
    "Turbo", "Boost", "Voltage", "Ampere", "Current", "Torque",
    "Horsepower", "Throttle", "Idle", "CruiseControl", "SpeedLimit",
    "Autonomous", "ADAS", "Collision", "LaneDeparture",
]

def strings_ascii(data, minlen=4):
    return re.findall(rb"[\x20-\x7e]{%d,}" % minlen, data)

def strings_u16(data, minlen=4):
    return [s.decode("utf-16le", "ignore") for s in
            re.findall(rb"(?:[\x20-\x7e]\x00){%d,}" % minlen, data)]

def main():
    target = sys.argv[1]
    kws = DEFAULT_KEYWORDS
    if "--keywords" in sys.argv:
        kws = sys.argv[sys.argv.index("--keywords")+1].split(",")
    files = []
    if os.path.isdir(target):
        for root, _, names in os.walk(target):
            for n in names:
                files.append(os.path.join(root, n))
    else:
        files = [target]
    hits = {}
    for f in files:
        try:
            data = open(f, "rb").read()
        except OSError:
            continue
        found = set()
        for s in strings_ascii(data) + strings_u16(data):
            ss = s if isinstance(s, str) else s.decode("latin1")
            for kw in kws:
                if kw in ss:
                    found.add(kw)
        if found:
            hits[f] = found
    for f, kws_ in sorted(hits.items()):
        print(f, "|", ",".join(sorted(kws_)))

if __name__ == "__main__":
    main()
