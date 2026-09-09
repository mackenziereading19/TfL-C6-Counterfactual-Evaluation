# Raw Measurement QA

## Decision

RAW_MEASUREMENT_GATE=PASS

PROJECT_STATE=IMPLEMENTATION_GO

## Source panel

Primary analysis source files:
20 Central count CSV files.

Periods:
- 2014 Q1 through 2017 Q4
- 2019 Q1 through 2019 Q4

2018 construction / transition files are intentionally excluded from the
primary analysis dataset at this stage.

## Schema

All 20 source files use the same fields:

Wave
SiteID
Date
Weather
Time
Day
Round
Direction
Path
Mode
Count

UNIQUE_HEADER_COUNT=1

## Treatment-panel completeness

The only missing treatment-site/wave combinations are the previously
documented availability gaps for:

- ML0206 — Warner Street
- ML0207 — Pakenham Street

No additional unexplained treatment-panel missingness was detected.

## Measurement structure

For every observed treatment-site/wave combination:

- 256 rows
- 64 unique time intervals
- time coverage 06:00 through 21:45
- 15-minute interval structure
- Round A
- Path recorded as n/a
- two directional streams
- cycling modes:
  - Cycle hire bikes
  - Private cycles

Direction varies appropriately with street orientation:
- northbound / southbound
- eastbound / westbound

## Date interpretation

A site-wave may contain records associated with several survey dates.

This does not by itself represent several independent 16-hour observations.

TfL documentation states that a location may be counted over several days
but ultimately form one standardized 16-hour count set for the wave.

Therefore Date must not be treated as an independent repeated-observation
unit without further validation.

## Harmonisation decision

For the primary cycling-volume outcome:

CYCLE_COUNT =
    Private cycles
    +
    Cycle hire bikes

subject to row-level numeric and duplicate QA.

Direction should initially be summed to site-wave total after validating
that directional records are mutually exclusive components of the same
count.

## Remaining implementation gates

Before estimating intervention-associated change:

1. construct canonical site-wave cycling totals;
2. verify no duplicate counting keys;
3. verify numeric Count integrity;
4. build eligible strategic-panel donor universe;
5. remove treatment/exposure/contamination locations;
6. assess pre-treatment trajectory similarity;
7. freeze donor-selection rules before inspecting estimated treatment
   effects;
8. run placebo and sensitivity diagnostics.

## Claim boundary

RAW_MEASUREMENT_GATE_PASS != CAUSAL_IDENTIFICATION_PASS

CONSISTENT_COUNT_STRUCTURE != VALID_COUNTERFACTUAL

MULTIPLE_TREATED_COUNTERS != MULTIPLE_INDEPENDENT_TREATMENTS

IMPLEMENTATION_GO != CONFIRMED_CAUSAL_EFFECT
