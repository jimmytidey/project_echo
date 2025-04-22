# Summary
The document persists in its detailed overview of the junction assessment, this time providing an extended look into base year PM scenarios across different streams, accounting for the capacity and throughput.

<pageno> Page 42</pageno>

# Base 2034 + CD + PD + SCC, PM

## Data Errors and Warnings
No errors or warnings

## Junction Network

### Junctions

| Junction | Name | Junction type | Use circulating lanes | Arm order | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|
| 1 | Weatherhill Rd/Chapel Rd | Mini Rbt | Mini-roundabout |  | 1, 2, 3 | 9.54 | A |

### Junction Network

| Driving side | Lighting | Road surface | In London | Network delay (s) | Network LOS |
|---|---|---|---|---|---|
| Left | Normal/unknown | Normal/unknown |  | 9.54 | A |


## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| 9 | Base 2034 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |
| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |


### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road | ✓ |  | 392 | 100.000 |
| Redehall Road | ✓ |  | 496 | 100.000 |
| Weatherhill Road | ✓ |  | 395 | 100.000 |


## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 245 | 147 |
| Redehall Road | 202 | 0 | 294 |
| Weatherhill Road | 103 | 292 | 0 |

## Vehicle Mix

### Heavy Vehicle Percentages

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 0 | 0 |
| Redehall Road | 10 | 10 | 10 |
| Weatherhill Road | 10 | 10 | 0 |

<pageno> Page 43</pageno>

# Results

## Results Summary for whole modelled period

| Arm | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| Chapel Road | 0.33 | 4.49 | 0.5 | A |
| Redehall Road | 0.62 | 11.74 | 1.8 | B |
| Weatherhill Road | 0.56 | 11.79 | 1.4 | B |

## Main Results for each time segment

### 16:45-17:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 295 | 218 | 1411 | 0.209 | 294 | 0.3 | 3.541 | A |
| Redehall Road | 373 | 110 | 916 | 0.408 | 370 | 0.7 | 7.222 | A |
| Weatherhill Road | 297 | 151 | 809 | 0.368 | 295 | 0.6 | 7.669 | A |

### 17:00-17:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 352 | 262 | 1370 | 0.257 | 352 | 0.4 | 3.890 | A |
| Redehall Road | 446 | 132 | 902 | 0.494 | 445 | 1.1 | 8.634 | A |
| Weatherhill Road | 355 | 181 | 793 | 0.448 | 354 | 0.9 | 9.010 | A |

### 17:15-17:30

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 432 | 320 | 1315 | 0.328 | 431 | 0.5 | 4.477 | A |
| Redehall Road | 546 | 162 | 883 | 0.618 | 543 | 1.7 | 11.563 | B |
| Weatherhill Road | 435 | 221 | 771 | 0.564 | 433 | 1.4 | 11.639 | B |

### 17:30-17:45

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 432 | 321 | 1314 | 0.329 | 432 | 0.5 | 4.489 | A |
| Redehall Road | 546 | 162 | 883 | 0.618 | 546 | 1.8 | 11.741 | B |
| Weatherhill Road | 435 | 222 | 771 | 0.564 | 435 | 1.4 | 11.789 | B |

### 17:45-18:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 352 | 264 | 1368 | 0.258 | 353 | 0.4 | 3.904 | A |
| Redehall Road | 446 | 132 | 902 | 0.494 | 449 | 1.1 | 8.788 | A |
| Weatherhill Road | 355 | 183 | 792 | 0.448 | 357 | 0.9 | 9.150 | A |

### 18:00-18:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 295 | 221 | 1409 | 0.210 | 295 | 0.3 | 3.557 | A |
| Redehall Road | 373 | 111 | 916 | 0.408 | 375 | 0.8 | 7.339 | A |
| Weatherhill Road | 297 | 153 | 808 | 0.368 | 298 | 0.6 | 7.789 | A |

<pageno> Page 44</pageno>

# Junctions 10

## PICADY 10 - Priority Intersection Module

* Version: 10.0.3.1598
* Copyright TRL Software Limited, 2021

For sales and distribution information, program advice and maintenance, contact TRL Software:
+44 (0)1344 379777 software@trl.co.uk trisoftware.com

The users of this computer program for the solution of an engineering problem are in no way relieved of their responsibility for the correctness of the solution

Filename: 23.09.27 - J3 Redehall Road_Plough Road Crossroads (SCC).j10
Path: \\vtp-cloud\Projects\Rydon_5002\2001_Smallfield\Analysis\Modelling\23.09.27 Junction Assessment
Report generation date: 27/09/2023 16:25:46

* *Observed 2022 SCC, AM*
* *Observed 2022 SCC, PM*
* *Base 2029 + CD + PD + SCC, AM*
* *Base 2029 + CD + PD + SCC, PM*
* *Base 2034 + CD + PD + SCC, AM*
* *Base 2034 + CD + PD + SCC, PM*

## Summary of junction performance

|  | AM | PM |
|---|---|---|
|  | Queue (PCU) | Delay (s) | RFC | LOS | Queue (PCU) | Delay (s) | RFC | LOS |
| **Observed 2022 SCC** |  |  |  |  |  |  |  |  |
| Stream B-CD | 0.2 | 11.08 | 0.16 | B | 0.4 | 17.78 | 0.28 | C |
| Stream B-AD | 1.2 | 23.19 | 0.54 | C | 2.3 | 37.00 | 0.69 | E |
| Stream A-BCD | 0.0 | 0.00 | 0.00 | A | 0.0 | 0.00 | 0.00 | A |
| Stream D-AB | 0.2 | 8.61 | 0.13 | A | 0.1 | 8.00 | 0.08 | A |
| Stream D-BC | 0.1 | 11.41 | 0.08 | B | 0.1 | 11.85 | 0.09 | B |
| Stream C-ABD | 0.2 | 5.73 | 0.13 | A | 0.3 | 6.76 | 0.17 | A |
| **Base 2029 + CD + PD + SCC** |  |  |  |  |  |  |  |  |
| Stream B-CD | 0.4 | 14.57 | 0.24 | B | 0.9 | 35.47 | 0.48 | E |
| Stream B-AD | 1.9 | 31.61 | 0.64 | D | 4.2 | 63.12 | 0.82 | F |
| Stream A-BCD | 0.0 | 0.00 | 0.00 | A | 0.0 | 0.00 | 0.00 | A |
| Stream D-AB | 0.2 | 8.90 | 0.14 | A | 0.1 | 8.35 | 0.09 | A |
| Stream D-BC | 0.1 | 12.12 | 0.09 | B | 0.1 | 12.84 | 0.10 | B |
| Stream C-ABD | 0.3 | 5.90 | 0.15 | A | 0.4 | 7.09 | 0.22 | A |
| **Base 2034 + CD + PD + SCC** |  |  |  |  |  |  |  |  |
| Stream B-CD | 0.4 | 15.79 | 0.26 | C | 1.5 | 55.32 | 0.60 | F |
| Stream B-AD | 2.1 | 34.54 | 0.66 | D | 5.3 | 77.81 | 0.86 | F |
| Stream A-BCD | 0.0 | 0.00 | 0.00 | A | 0.0 | 0.00 | 0.00 | A |
| Stream D-AB | 0.2 | 9.03 | 0.15 | A | 0.1 | 8.41 | 0.09 | A |
| Stream D-BC | 0.1 | 12.31 | 0.09 | B | 0.1 | 13.11 | 0.11 | B |
| Stream C-ABD | 0.3 | 5.92 | 0.16 | A | 0.4 | 7.16 | 0.23 | A |

There are warnings associated with one or more model runs - see the 'Data Errors and Warnings' tables for each Analysis or Demand Set.
Values shown are the highest values encountered over all time segments. Delay is the maximum value of average delay per arriving vehicle.

<pageno> Page 45</pageno>

```markdown
# File summary

## File Description

| Title | Redehall Rd/Plough Rd/Wheelers Ln Crossroads |
|---|---|
| Location | Smallfield |
| Site number |  |
| Date | 18/10/2022 |
| Version | 0.1 (new file) |
| Status |  |
| Identifier |  |
| Client | Rydon Homes Limited |
| Jobnumber | 5002/2001 |
| Enumerator | VTP\SBurbury |
| Description |  |

## Units

| Distance units | Speed units | Traffic units input | Traffic units results | Flow units | Average delay units | Total delay units | Rate of delay units |
|---|---|---|---|---|---|---|---|
| m | kph | PCU | PCU | pcu/hr | s | Min | perMin |


![Redehall Road (N) / Redehall Road (S) / Wheelers Lane / Plough Road Intersection Diagram](image.png)

_The junction diagram reflects the last run of Junctions._
```