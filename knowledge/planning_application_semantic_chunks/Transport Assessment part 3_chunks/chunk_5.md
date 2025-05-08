# Summary
Continuation of the breakdown of data errors, warnings, and detailed examination of junction network characteristics and demand overview alongside traffic results.

<pageno> Page 9</pageno>

# File summary

## File Description

Title: Proposed Site Access A
Location: Smallfield
Site number: 
Date: 12/10/2022
Version: 0.1 (new file)
Status: 
Identifier: 
Client: Rydon Homes Limited
Jobnumber: 5002/2001
Enumerator: VTP\SBurbury
Description: 

# Units

Distance units: m
Speed units: kph
Traffic units input: PCU
Traffic units results: PCU
Flow units: perHour
Average delay units: s
Total delay units: Min
Rate of delay units: perMin

# Analysis Options

Calculate Queue Percentiles
Calculate residual capacity
RFC Threshold: 0.85
Average Delay threshold (s): 36.00
Queue threshold (PCU): 20.00

# Demand Set Summary

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D2 | Observed 2022 | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D5 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D6 | Base 2034 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D7 | Base 2034 + CD + PD + SCC + 3FE | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D8 | Base 2034 + CD + PD + SCC + 3FE | PM | ONE HOUR | 16:45 | 18:15 | 15 |

# Analysis Set Details

| ID | Network flow scaling factor (%) |
|---|---|
| A1 | 100.000 |

<pageno> Page 10</pageno>

# Observed 2022, AM

## Data Errors and Warnings

| Severity | Area | Item | Description |
|---|---|---|---|
| Warning | Minor arm flare | Site Access - Minor arm geometry | Is flare very short? Estimated flare length is zero but has been increased to 1 because a zero flare length is not allowed. |
| Warning | Minor arm visibility to right | Site Access - Minor arm geometry | Visibility to right expected to have two components if the arm has two lanes, or two lanes in a flared section. |
| Warning | Major arm width | Chapel Road (N) - Major arm geometry | For two-way major roads, please interpret results with caution if the total major carriageway width is less than 6m. |

## Junction Network

### Junctions

| Junction | Name | Junction type | Arm A Direction | Arm B Direction | Arm C Direction | Use circulating lanes | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|---|---|
| 1 | Proposed Site Access A | T-Junction | Two-way | Two-way | Two-way |  | 0.00 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 0.00 | A |

## Arms

### Arms

| Arm | Name | Description | Arm type |
|---|---|---|---|
| A | Chapel Road (S) |  | Major |
| B | Site Access |  | Minor |
| C | Chapel Road (N) |  | Major |

## Major Arm Geometry

| Arm | Width of carriageway (m) | Has kerbed central reserve | Has right-turn storage | Visibility for right turn (m) | Blocks? | Blocking queue (PCU) |
|---|---|---|---|---|---|---|
| Chapel Road (N) | 5.80 |  |  | 237.3 | ✓ | 0.00 |
_Geometries for Arm C are measured opposite Arm B. Geometries for Arm A (if relevant) are measured opposite Arm D._

## Minor Arm Geometry

| Arm | Minor arm type | Width at give-way (m) | Width at 5m (m) | Width at 10m (m) | Width at 15m (m) | Width at 20m (m) | Estimate flare length | Flare length (PCU) | Visibility to left (m) | Visibility to right (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| Site Access | One lane plus flare | 8.30 | 3.40 | 3.00 | 3.00 | 3.00 | ✓ | 1.00 | 50 | 47 |

## Slope / Intercept / Capacity

### Priority Intersection Slopes and Intercepts

| Stream | Intercept (PCU/hr) | Slope for A-B | Slope for A-C | Slope for C-A | Slope for C-B |
|---|---|---|---|---|---|
| B-A | 533 | 0.098 | 0.248 | 0.156 | 0.354 |
| B-C | 729 | 0.113 | 0.285 |  |  |
| C-B | 711 |  |  | 0.278 | 0.278 |

_The slopes and intercepts shown above include custom intercept adjustments only._
_Streams may be combined, in which case capacity will be adjusted._
_Values are shown for the first time segment only; they may differ for subsequent time segments._

<pageno> Page 11</pageno>

# Traffic Demand

## Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 | AM | ONE HOUR | 07:45 | 08:15 | 15 |

Vehicle mix source: HV Percentages
PCU Factor for a HV (PCU): 2.00

## Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  | ✓ | 311 | -20.048 |
| Site Access |  |  | 0 | 0.000 |
| Chapel Road (N) |  | ✓ | 196 | -20.000 |

## Origin-Destination Data

Demand (PCU/hr)

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 0 | 311 |
| Site Access | 0 | 0 | 0 |
| Chapel Road (N) | 196 | 0 | 0 |

## Vehicle Mix

Heavy Vehicle Percentages

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 10 | 10 |
| Site Access | 10 | 0 | 10 |
| Chapel Road (N) | 10 | 10 | 0 |


# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.00 | 0.00 | 0.0 | A |
| B-A | 0.00 | 0.00 | 0.0 | A |
| C-AB | 0.00 | 0.00 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |