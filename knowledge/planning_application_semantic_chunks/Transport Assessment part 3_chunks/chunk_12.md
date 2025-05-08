# Summary
Investigation of mini roundabout performance continues with more in-depth tables and figures relating to traffic demand, throughput, and queue percentiles during the 'Observed 2022 PM' scenario.

<pageno> Page 30</pageno>

```markdown
# File summary

## File Description

Title: Chapel Rd/Weatherhill Rd Mini Rbt
Location: Smallfield
Site number: 
Date: 11/10/2022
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
Total delay units: -Min
Rate of delay units: perMin

# Analysis Options

Mini-roundabout model: JUNCTIONS 9
Calculate Queue Percentiles: 
Calculate residual capacity: 
RFC Threshold: 0.85
Average Delay threshold (s): 36.00
Queue threshold (PCU): 20.00

# Demand Set Summary

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D2 | Observed 2022 | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D3 | Base 2034 + CD + PD | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D4 | Base 2034 + CD + PD | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| D5 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |
| D6 | Base 2034 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |

# Analysis Set Details

| ID | Network flow scaling factor (%) |
|---|---|
| A1 | 100.000 |
```

<pageno> Page 31</pageno>

# Observed 2022, AM

## Data Errors and Warnings
No errors or warnings

## Junction Network

### Junctions
| Junction | Name | Arms | Junction type | Use circulating lanes | Arm order | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|---|
| 1 | Weatherhill Rd/Chapel Rd Mini Rbt |  | Mini-roundabout |  | 1, 2, 3 | 8.72 | A |

### Junction Network
| Driving side | Lighting | Road surface | In London | Network delay (s) | Network LOS |
|---|---|---|---|---|---|
| Left | Normal/unknown | Normal/unknown |  | 8.72 | A |


## Arms

### Arms
| Arm | Name | Description |
|---|---|---|
| 1 | Chapel Road |  |
| 2 | Redehall Road |  |
| 3 | Weatherhill Road |  |

## Mini Roundabout Geometry

| Arm | Approach road half-width (m) | Minimum approach road half-width (m) | Entry width (m) | Effective flare length (m) | Distance to next arm (m) | Entry corner kerb line distance (m) | Gradient over 50m (%) | Kerbed central island |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 3.40 | 3.40 | 5.00 | 5.4 | 16.90 | 20.00 | 0.0 |  |
| Redehall Road | 3.00 | 3.00 | 3.60 | 5.5 | 9.90 | 15.40 | 0.0 |  |
| Weatherhill Road | 3.60 | 3.60 | 4.90 | 1.3 | 11.00 | 14.70 | 0.0 | ✓ |

## Slope / Intercept / Capacity

### Roundabout Slope and Intercept used in model
| Arm | Final slope | Final intercept (PCU/hr) |
|---|---|---|
| Chapel Road | 0.943 | 1617 |
| Redehall Road | 0.637 | 986 |
| Weatherhill Road | 0.535 | 889 |

The slope and intercept shown above include any corrections and adjustments.

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D1 | Observed 2022 | AM | ONE HOUR | 07:45 | 09:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

<pageno> Page 32</pageno>

# Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road |  | ✓ | 196 | 100.000 |
| Redehall Road |  | ✓ | 474 | 100.000 |
| Weatherhill Road |  | ✓ | 365 | 100.000 |

# Origin-Destination Data

Demand (PCU/hr)

| From | Chapel Road | Redehall Road | Weatherhill Road |
|---|---|---|---|
| Chapel Road | 0 | 138 | 58 |
| Redehall Road | 201 | 0 | 273 |
| Weatherhill Road | 110 | 255 | 0 |

# Vehicle Mix

Heavy Vehicle Percentages

| From | Chapel Road | Redehall Road | Weatherhill Road |
|---|---|---|---|
| Chapel Road | 0 | 10 | 10 |
| Redehall Road | 10 | 0 | 10 |
| Weatherhill Road | 10 | 10 | 0 |

# Results

## Results Summary for whole modelled period

| Arm | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| Chapel Road | 0.16 | 3.48 | 0.2 | A |
| Redehall Road | 0.55 | 9.35 | 1.3 | A |
| Weatherhill Road | 0.52 | 10.72 | 1.2 | B |

## Main Results for each time segment

**07:45 - 08:00**

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 148 | 30 | 1437 | 0.103 | 147 | 0.1 | 3.070 | A |
| Redehall Road | 357 | 44 | 958 | 0.372 | 354 | 0.6 | 6.528 | A |
| Weatherhill Road | 275 | 150 | 809 | 0.340 | 273 | 0.6 | 7.352 | A |

**08:00 - 08:15**

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 176 | 34 | 1401 | 0.126 | 176 | 0.2 | 3.232 | A |
| Redehall Road | 426 | 52 | 953 | 0.447 | 425 | 0.9 | 7.489 | A |
| Weatherhill Road | 328 | 180 | 793 | 0.414 | 327 | 0.8 | 8.487 | A |

<pageno> Page 33</pageno>

# TRL _The Future Laboratory_

Generated on 27/09/2023 16:14:43 using Junctions 10 (10.0.3.1598)

## 08:15 - 08:30

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 216 | 280 | 1353 | 0.160 | 216 | 0.2 | 3.481 | A |
| Redehall Road | 522 | 64 | 945 | 0.552 | 520 | 1.3 | 9.270 | A |
| Weatherhill Road | 402 | 221 | 771 | 0.521 | 400 | 1.2 | 10.618 | B |

## 08:30 - 08:45

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 216 | 281 | 1352 | 0.160 | 216 | 0.2 | 3.484 | A |
| Redehall Road | 522 | 64 | 945 | 0.552 | 522 | 1.3 | 9.345 | A |
| Weatherhill Road | 402 | 221 | 771 | 0.521 | 402 | 1.2 | 10.718 | B |

## 08:45 - 09:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 176 | 230 | 1399 | 0.126 | 176 | 0.2 | 3.240 | A |
| Redehall Road | 426 | 52 | 953 | 0.447 | 428 | 0.9 | 7.570 | A |
| Weatherhill Road | 328 | 181 | 792 | 0.414 | 330 | 0.8 | 8.586 | A |

## 09:00 - 09:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 148 | 193 | 1435 | 0.103 | 148 | 0.1 | 3.075 | A |
| Redehall Road | 357 | 44 | 958 | 0.372 | 358 | 0.7 | 6.605 | A |
| Weatherhill Road | 275 | 152 | 808 | 0.340 | 276 | 0.6 | 7.448 | A |