# Summary
The analysis progresses with systematic observations and detailed examinations under the junction module dedicated to priority intersection slopes, complete with demand overview, origin-destination data, and heavy vehicle percentages.

<pageno> Page 20</pageno>

# Base 2034 + CD + PD + SCC, PM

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
| 1 | Proposed Site Access A | T-Junction | Two-way | Two-way | Two-way |  | 0.81 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 0.81 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D6 | Base 2034 + CD + PD + SCC | PM | ONE HOUR | 16:45 | 18:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |


### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  |  | 306 | 100.000 |
| Site Access | ✓ | ✓ | 40 | 100.000 |
| Chapel Road (N) | ✓ |  | 390 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 54 | 252 |
| Site Access | 27 | 0 | 13 |
| Chapel Road (N) | 365 | 25 | 0 |

## Vehicle Mix

<pageno> Page 21</pageno>

```markdown
# Heavy Vehicle Percentages

| From | To |
|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 10 | 10 |
| Site Access | 10 | 0 | 10 |
| Chapel Road (N) | 10 | 10 | 0 |

# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.02 | 6.97 | 0.0 | A |
| B-A | 0.08 | 10.92 | 0.1 | B |
| C-AB | 0.06 | 4.98 | 0.1 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

## Main Results for each time segment

### 16:45 - 17:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 10 | 612 | 0.016 | 10 | 0.0 | 6.576 | A |
| B-A | 20 | 440 | 0.046 | 20 | 0.1 | 9.432 | A |
| C-AB | 28 | 823 | 0.034 | 28 | 0.1 | 4.980 | A |
| C-A | 265 |  |  | 265 |  |  |  |
| A-B | 41 |  |  | 41 |  |  |  |
| A-C | 190 |  |  | 190 |  |  |  |

### 17:00 - 17:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 12 | 600 | 0.019 | 12 | 0.0 | 6.735 | A |
| B-A | 24 | 420 | 0.058 | 24 | 0.1 | 10.007 | B |
| C-AB | 37 | 847 | 0.043 | 37 | 0.1 | 4.886 | A |
| C-A | 314 |  |  | 314 |  |  |  |
| A-B | 49 |  |  | 49 |  |  |  |
| A-C | 227 |  |  | 227 |  |  |  |

### 17:15 - 17:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 14 | 582 | 0.025 | 14 | 0.0 | 6.970 | A |
| B-A | 30 | 392 | 0.076 | 30 | 0.1 | 10.912 | B |
| C-AB | 51 | 882 | 0.058 | 51 | 0.1 | 4.764 | A |
| C-A | 379 |  |  | 379 |  |  |  |
| A-B | 59 |  |  | 59 |  |  |  |
| A-C | 277 |  |  | 277 |  |  |  |
```