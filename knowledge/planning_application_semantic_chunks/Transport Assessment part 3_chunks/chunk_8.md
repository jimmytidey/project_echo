# Summary
Continued analysis from the previous sections is provided, particularly focusing on network flow scaling factors and specific time segments in the 'Base 2034 + CD + PD + SCC, PM' scenario.

<pageno> Page 17</pageno>

# Base 2034 + CD + PD + SCC, AM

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
| 1 | Proposed Site Access A | T-Junction | Two-way | Two-way | Two-way |  | 1.41 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 1.41 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D5 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  | ✓ | 354 | 100.000 |
| Site Access |  | ✓ | 84 | 100.000 |
| Chapel Road (N) |  | ✓ | 219 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 19 | 335 |
| Site Access | 57 | 0 | 27 |
| Chapel Road (N) | 210 | 9 | 0 |

## Vehicle Mix

<pageno> Page 18</pageno>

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
| B-C | 0.05 | 7.62 | 0.1 | A |
| B-A | 0.15 | 11.52 | 0.2 | B |
| C-AB | 0.02 | 5.42 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

## Main Results for each time segment

### 07:45 - 08:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 20 | 590 | 0.034 | 20 | 0.0 | 6.943 | A |
| B-A | 43 | 449 | 0.095 | 42 | 0.1 | 9.721 | A |
| C-AB | 9 | 739 | 0.012 | 9 | 0.0 | 5.418 | A |
| C-A | 156 |  |  | 156 |  |  |  |
| A-B | 14 |  |  | 14 |  |  |  |
| A-C | 252 |  |  | 252 |  |  |  |

### 08:00 - 08:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 24 | 573 | 0.042 | 24 | 0.0 | 7.210 | A |
| B-A | 51 | 431 | 0.119 | 51 | 0.1 | 10.410 | B |
| C-AB | 11 | 746 | 0.015 | 11 | 0.0 | 5.383 | A |
| C-A | 186 |  |  | 186 |  |  |  |
| A-B | 17 |  |  | 17 |  |  |  |
| A-C | 301 |  |  | 301 |  |  |  |

### 08:15 - 08:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 30 | 549 | 0.054 | 30 | 0.1 | 7.618 | A |
| B-A | 63 | 406 | 0.154 | 63 | 0.2 | 11.506 | B |
| C-AB | 14 | 757 | 0.019 | 14 | 0.0 | 5.332 | A |
| C-A | 227 |  |  | 227 |  |  |  |
| A-B | 21 |  |  | 21 |  |  |  |
| A-C | 369 |  |  | 369 |  |  |  |
```

<pageno> Page 19</pageno>

```
# TRL

_Generated on 27/09/2023 16:10:20 using Junctions 10 (10.0.3.1598)_

## 08:30-08:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 30 | 549 | 0.054 | 30 | 0.1 | 7.620 | A |
| B-A | 63 | 406 | 0.154 | 63 | 0.2 | 11.520 | A |
| C-AB | 14 | 757 | 0.019 | 14 | 0.0 | 5.333 | A |
| C-A | 227 |  |  | 227 |  |  |  |
| A-B | 21 |  |  | 21 |  |  |  |
| A-C | 369 |  |  | 369 |  |  |  |

## 08:45-09:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 24 | 573 | 0.042 | 24 | 0.0 | 7.214 | A |
| B-A | 51 | 431 | 0.119 | 51 | 0.2 | 10.429 | B |
| C-AB | 11 | 746 | 0.015 | 11 | 0.0 | 5.385 | A |
| C-A | 186 |  |  | 186 |  |  |  |
| A-B | 17 |  |  | 17 |  |  |  |
| A-C | 301 |  |  | 301 |  |  |  |

## 09:00-09:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 20 | 590 | 0.034 | 20 | 0.0 | 6.952 | A |
| B-A | 43 | 449 | 0.096 | 43 | 0.1 | 9.750 | A |
| C-AB | 9 | 739 | 0.012 | 9 | 0.0 | 5.418 | A |
| C-A | 156 |  |  | 156 |  |  |  |
| A-B | 14 |  |  | 14 |  |  |  |
| A-C | 252 |  |  | 252 |  |  |  |
```