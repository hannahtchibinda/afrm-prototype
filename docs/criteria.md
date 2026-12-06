# Operational criteria and assumptions

All values live in `src/afrm/defaults/criteria.toml` and can be replaced with `--criteria`.
AFRM is a prototype using simulated data. **It is not for operational use.**

## Pre-flight fuel components

| Component | Rule | Basis |
|---|---|---|
| Taxi | Fixed per aircraft class | ICAO Annex 6 Part I component; value simulated |
| Trip | Breguet equation with forecast wind, plus climb allowance | ICAO component; simplified model |
| Contingency | Greater of 5 % of trip fuel or 5 min holding | ICAO / EASA basic scheme |
| Alternate | Breguet equation, still air | ICAO component; simplified model |
| Final reserve | 30 min holding | ICAO, turbine aeroplanes |

## Dispatch status

| Status | Condition | Basis |
|---|---|---|
| NO_GO | Fuel below required, or over capacity, MZFW, MTOW or MLW | Regulatory minimum and structural limits |
| MARGINAL | Usable margin after carriage penalty below 2 % of required | Project rule; a planning prompt |
| GO | Otherwise | |

## In-flight status

Based on the estimated fuel on arrival at the destination (EFOB).

| Status | Condition | Basis |
|---|---|---|
| NORMAL | EFOB >= alternate + final reserve | Diversion remains protected |
| CAUTION | EFOB < alternate + final reserve | Diversion no longer protected; project rule |
| MINIMUM_FUEL | EFOB < final reserve + 10 min holding | Models ICAO "minimum fuel"; 10 minutes is a project rule |
| EMERGENCY | EFOB < final reserve | Models ICAO "MAYDAY FUEL" |

## Burn estimation and data quality (project rules)

- **Burn ratio:** observed / modelled burn over the last 3 segments. It only applies when the excess is
  above gauge noise (0.5 % of capacity), and burning less than the model earns no credit.
- - **Discrepancy:** burn ratio of 1.08 or more in 2 valid readings in a row (CR-001).
- **Bad readings:** non-finite, physically impossible, or more than 2 % of capacity above prediction.
  The reading is excluded and the last status held. Two in a row force at least CAUTION.
- **Low readings are believed**, because a fall may be a genuine leak.

## Simplifying assumptions

1. Cruise-only Breguet model with constant L/D, TSFC and TAS; climb is a fixed air-distance allowance.
2. A single wind value per flight plan; in flight, the latest wind is assumed to persist.
3. Still air on the diversion leg.
4. Holding uses a separate L/D and TSFC at one fixed condition.
5. Fuel is one total quantity; tanks, imbalance and density are not modelled.
6. Aircraft classes are generic round figures, not certified data.
7. A low-reading gauge fault cannot be told apart from a leak.
8. The simulator's climb, descent and efficiency factors are modelling judgements, not measured data.
