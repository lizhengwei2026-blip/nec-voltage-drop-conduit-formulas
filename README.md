# NEC Voltage Drop, Watts-to-Amps & Conduit Fill Reference Formulas

[![NoLogin Verified](https://nologin.tools/badges/flat.svg)](https://nologin.tools/badge/wirecalcs-com "Verified by NoLoginTools.org")

Lightweight zero-dependency Python reference based on **NEC Chapter 9 Table 8** copper resistance constants and **NEC 210.19 / 215.2** 3% branch-circuit voltage drop guidelines.

Interactive browser calculators with full aluminum/copper tables and conduit fill visuals are hosted at **[WireCalcs](https://wirecalcs.com/)**.

## Included Formulas

- `calc_voltage_drop()`: Single-phase (`2 × I × L × R`) and three-phase (`√3 × I × L × R`) NEC voltage drop and percentage compliance check.
- `watts_to_amps()`: Single-phase and three-phase load current conversion for 120V / 240V / 208V / 480V circuits.

## Online Electrical Calculators

- [NEC Voltage Drop Calculator](https://wirecalcs.com/)
- [Wire Size & AWG Gauge Calculator](https://wirecalcs.com/wire-size-calculator/)
- [NEC Conduit Fill Calculator](https://wirecalcs.com/conduit-fill-calculator/)
- [Watts to Amps Calculator](https://wirecalcs.com/watts-to-amps-calculator/)

```bash
python3 -m unittest test_nec_formulas.py
```
