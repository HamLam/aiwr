"""Deterministic pseudo-technical document generation for long-context tests."""
import random

A = [
    "relay", "valve", "sensor", "actuator", "coupler", "manifold", "bypass", "gasket",
    "throttle", "regulator", "diode", "clamp", "bushing", "flange", "governor",
    "interlock", "jig", "kicker", "louver", "manometer", "nozzle", "orifice",
    "pin", "quench", "ratchet", "spool", "turbine", "unloader", "vent", "wedge",
]
B = [
    "assembly", "circuit", "drum", "exchanger", "feed", "grid", "housing",
    "impeller", "junction", "kern", "lattice", "module", "network", "piston",
    "quartz", "rack", "stator", "trolley", "uplink", "vane",
]


def _sentence(rng):
    n1 = rng.randint(1, 999)
    n2 = rng.randint(1, 9999)
    pct = rng.randint(1, 100)
    return (
        "The %s in the %s was inspected at interval %d and recorded a drift of %d "
        "milli-units, which is %d percent of the nominal envelope; the maintenance log "
        "for unit %d notes that the %s remained within specification and the %s was "
        "calibrated on shift %d with no corrective action required."
        % (
            rng.choice(A), rng.choice(B), n1, n2, pct, rng.randint(1, 40),
            rng.choice(A), rng.choice(B), rng.randint(1, 4),
        )
    )


def est_tokens(text):
    """Rough estimate; the API's prompt_tokens is the ground truth we log."""
    return len(text) // 4


def sentence_stream(rng, target_chars):
    out = []
    chars = 0
    while chars < target_chars:
        s = _sentence(rng)
        out.append(s)
        chars += len(s)
    return " ".join(out)


def chapter(rng):
    head = "SECTION - routine inspection log, unit %d, shift %d." % (
        rng.randint(1, 40), rng.randint(1, 4)
    )
    paras = [" ".join(_sentence(rng) for _ in range(5)) for _ in range(8)]
    return head + "\n\n" + "\n\n".join(paras)
