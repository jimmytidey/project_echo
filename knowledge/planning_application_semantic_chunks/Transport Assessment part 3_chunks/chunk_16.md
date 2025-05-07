# Summary
An exploration of augmented AM scenario data continues, as previous patterns of analysis are reapplied to offer a holistic view of traffic junction performance and operation sustainability.

<pageno> Page 46</pageno>

# TRL

Generated on 27/09/2023 16:26:28 using Junctions 10 (10.0.3.1598)

## Analysis Options

| Calculate Queue Percentiles | Calculate residual capacity | RFC Threshold | Average Delay threshold (s) | Queue threshold (PCU) |
|---|---|---|---|---|
| √ |  | 0.85 | 36.00 | 20.00 |

## Demand Set Summary

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D2 | Observed 2022 SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D3 | Base 2029 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D4 | Base 2029 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D5 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D6 | Base 2034 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |


## Analysis Set Details

| ID | Network flow scaling factor (%) |
|---|---|
| A1 | 100.000 |

<pageno> Page 47</pageno>

# Observed 2022 SCC, AM

## Data Errors and Warnings

| Severity | Area | Item | Description |
|---|---|---|---|
| Warning | Major arm width | Redehall Road (N) - Major arm geometry | For two-way major roads, please interpret results with caution if the total major carriageway width is less than 6m. |
| Warning | Minor arm flare | Plough Road - Minor arm geometry | Is flare very short? Estimated flare length is zero but has been increased to 1 because a zero flare length is not allowed. |
| Warning | Minor arm visibility to right | Plough Road - Minor arm geometry | Visibility to right expected to have two components if the arm has two lanes, or two lanes in a flared section. |
| Warning | Major arm width | Redehall Road (S) - Major arm geometry | For two-way major roads, please interpret results with caution if the total major carriageway width is less than 6m. |
| Warning | Minor arm visibility to right | Wheelers Lane - Minor arm geometry | Visibility to right expected to have two components if the arm has two lanes, or two lanes in a flared section. |

## Junction Network

### Junctions

| Junction | Name | Junction type | Arm A Direction | Arm B Direction | Arm C Direction | Arm D Direction | Use circulating lanes | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Redehall Rd/Plough Rd/Wheelers Ln Crossroads | Crossroads | Two-way | Two-way | Two-way | Two-way |  | 6.20 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 6.20 | A |

## Arms

### Arms

| Arm | Name | Description | Arm type |
|---|---|---|---|
| A | Redehall Road (N) |  | Major |
| B | Plough Road |  | Minor |
| C | Redehall Road (S) |  | Major |
| D | Wheelers Lane |  | Minor |

## Major Arm Geometry

| Arm | Width of carriageway (m) | Has kerbed central reserve | Has right-turn storage | Visibility for right turn (m) | Blocks? | Blocking queue (PCU) |
|---|---|---|---|---|---|---|
| Redehall Road (N) | 5.90 |  |  | 250.0 | ✓ | 0.00 |
| Redehall Road (S) | 5.90 |  |  | 250.0 | ✓ | 0.00 |

*Geometries for Arm C are measured opposite Arm B. Geometries for Arm A (if relevant) are measured opposite Arm D.*

## Minor Arm Geometry

| Arm | Minor arm type | Width at give-way (m) | Width at 5m (m) | Width at 10m (m) | Width at 15m (m) | Width at 20m (m) | Estimate flare length | Flare length (PCU) | Visibility to left (m) | Visibility to right (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| Plough Road | One lane plus flare | 10.00 | 4.50 | 3.10 | 3.00 | 3.00 | ✓ | 1.00 | 18 | 22 |
| Wheelers Lane | One lane plus flare | 10.00 | 4.80 | 3.00 | 3.00 | 3.00 | ✓ | 1.00 | 25 | 17 |

<pageno> Page 48</pageno>

```markdown
# Slope / Intercept / Capacity

## Priority Intersection Slopes and Intercepts

| Stream | Intercept (PCU/hr) | Slope for A-B | Slope for A-C | Slope for A-D | Slope for B-A | Slope for B-C | Slope for B-D | Slope for C-A | Slope for C-B | Slope for C-D | Slope for D-A | Slope for D-B | Slope for D-C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-D | 719 |  |  |  | 0.095 | 0.240 | 0.240 |  | 0.280 | 0.400 | 0.280 |  |  |
| B-A | 518 | 0.095 | 0.240 | 0.240 |  |  |  | 0.151 | 0.342 |  |  |  |  |
| B-C | 642 | 0.099 | 0.250 | 0.250 |  |  |  |  |  |  |  |  |  |
| B-D, nearside lane | 497 | 0.091 | 0.230 | 0.230 |  |  |  |  |  |  | 0.145 | 0.328 | 0.145 |
| B-D, offside lane | 518 | 0.095 | 0.240 | 0.240 |  |  |  |  |  |  | 0.151 | 0.342 | 0.151 |
| C-B | 719 |  | 0.280 | 0.280 |  |  | 0.400 |  |  |  |  |  |  |
| D-A | 686 |  |  |  |  |  |  |  |  |  |  | 0.267 | 0.106 |
| D-B, nearside lane | 534 |  | 0.155 | 0.155 | 0.353 |  |  |  |  |  |  | 0.247 | 0.247 | 0.098 |
| D-B, offside lane | 523 |  | 0.152 | 0.152 | 0.346 |  |  |  |  |  |  | 0.242 | 0.242 | 0.096 |
| D-C | 523 |  | 0.152 | 0.346 | 0.121 |  | 0.242 | 0.242 | 0.242 | 0.242 | 0.096 |  |  |

The slopes and intercepts shown above include custom intercept adjustments only.
Streams may be combined, in which case capacity will be adjusted.
Values are shown for the first time segment only; they may differ for subsequent time segments.

# Traffic Demand

## Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |

Vehicle mix source: HV Percentages
PCU Factor for a HV (PCU): 2.00

## Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Redehall Road (N) | ✓ | ✓ | 353 | 100.000 |
| Plough Road | ✓ | ✓ | 238 | 100.000 |
| Redehall Road (S) | ✓ | ✓ | 308 | 100.000 |
| Wheelers Lane | ✓ | ✓ | 92 | 100.000 |

# Origin-Destination Data

## Demand (PCU/hr)

| From | To |  |  |  |
|---|---|---|---|---|
|  | Redehall Road (N) | Plough Road | Redehall Road (S) | Wheelers Lane |
| Redehall Road (N) | 0 | 197 | 156 | 0 |
| Plough Road | 178 | 0 | 60 | 0 |
| Redehall Road (S) | 249 | 59 | 0 | 0 |
| Wheelers Lane | 50 | 28 | 14 | 0 |


# Vehicle Mix

## Heavy Vehicle Percentages

| From | To |  |  |  |
|---|---|---|---|---|
|  | Redehall Road (N) | Plough Road | Redehall Road (S) | Wheelers Lane |
| Redehall Road (N) | 0 | 10 | 10 | 10 |
| Plough Road | 10 | 0 | 10 | 10 |
| Redehall Road (S) | 10 | 10 | 0 | 10 |
| Wheelers Lane | 10 | 10 | 10 | 0 |
```

<pageno> Page 49</pageno>

# Detailed Demand Data

## Demand for each time segment

| Time Segment | Arm | Demand (PCU/hr) | Demand in PCU (PCU/hr) |
|---|---|---|---|
| 07:45-08:00 | Redehall Road (N) | 266 | 266 |
|  | Plough Road | 179 | 179 |
|  | Redehall Road (S) | 232 | 232 |
|  | Wheelers Lane | 69 | 69 |
| 08:00-08:15 | Redehall Road (N) | 317 | 317 |
|  | Plough Road | 214 | 214 |
|  | Redehall Road (S) | 277 | 277 |
|  | Wheelers Lane | 83 | 83 |
| 08:15-08:30 | Redehall Road (N) | 389 | 389 |
|  | Plough Road | 262 | 262 |
|  | Redehall Road (S) | 339 | 339 |
|  | Wheelers Lane | 101 | 101 |
| 08:30-08:45 | Redehall Road (N) | 389 | 389 |
|  | Plough Road | 262 | 262 |
|  | Redehall Road (S) | 339 | 339 |
|  | Wheelers Lane | 101 | 101 |
| 08:45-09:00 | Redehall Road (N) | 317 | 317 |
|  | Plough Road | 214 | 214 |
|  | Redehall Road (S) | 277 | 277 |
|  | Wheelers Lane | 83 | 83 |
| 09:00-09:15 | Redehall Road (N) | 266 | 266 |
|  | Plough Road | 179 | 179 |
|  | Redehall Road (S) | 232 | 232 |
|  | Wheelers Lane | 69 | 69 |

# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-CD | 0.16 | 11.08 | 0.2 | B |
| B-AD | 0.54 | 23.19 | 1.2 | C |
| A-BCD | 0.00 | 0.00 | 0.0 | A |
| A-B |  |  |  |  |
| A-C |  |  |  |  |
| D-AB | 0.13 | 8.61 | 0.2 | A |
| D-BC | 0.08 | 11.41 | 0.1 | B |
| C-ABD | 0.13 | 5.73 | 0.2 | A |
| C-D |  |  |  |  |
| C-A |  |  |  |  |