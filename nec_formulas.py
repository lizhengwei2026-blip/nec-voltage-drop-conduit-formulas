"""Zero-dependency Python reference for NEC voltage drop, watts-to-amps, and EMT conduit fill."""
import math

# NEC Chapter 9 Table 8 uncoated copper DC resistance at 75C (Ohms per 1000 ft)
COPPER_OHMS_PER_KFT = {
    "14": 3.07, "12": 1.93, "10": 1.21, "8": 0.764,
    "6": 0.491, "4": 0.308, "3": 0.245, "2": 0.194,
    "1": 0.154, "1/0": 0.122, "2/0": 0.0967, "3/0": 0.0766, "4/0": 0.0608,
}

def calc_voltage_drop(amps: float, length_ft: float, awg: str, voltage: float = 120.0, phases: int = 1) -> dict:
    if awg not in COPPER_OHMS_PER_KFT:
        raise ValueError(f"Unsupported AWG: {awg}")
    r_per_ft = COPPER_OHMS_PER_KFT[awg] / 1000.0
    factor = 2.0 if phases == 1 else math.sqrt(3.0)
    vdrop = factor * amps * length_ft * r_per_ft
    pct = (vdrop / voltage) * 100.0
    return {"voltage_drop_v": round(vdrop, 2), "drop_percent": round(pct, 2), "nec_branch_ok": pct <= 3.0}

def watts_to_amps(watts: float, voltage: float = 120.0, power_factor: float = 1.0, phases: int = 1) -> float:
    denom = voltage * power_factor * (1.0 if phases == 1 else math.sqrt(3.0))
    return round(watts / denom, 2)
