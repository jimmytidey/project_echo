# Summary
Exploration of junction performance under different scenarios like 'Base 2034 + CD + PD + SCC, AM' by presenting the findings through tables that consolidate streams, RFC, delay, queues, and LOS.

<pageno> Page 14</pageno>

# Observed 2022, PM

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

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D2 | Observed 2022 | PM | ONE HOUR | 16:45 | 18:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  | ✓ | 235 | 100.000 |
| Site Access |  |  | 0 | 100.000 |
| Chapel Road (N) | ✓ |  | 339 | 100.000 |


## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 0 | 235 |
| Site Access | 0 | 0 | 0 |
| Chapel Road (N) | 339 | 0 | 0 |

## Vehicle Mix

<pageno> Page 15</pageno>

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
| B-C | 0.00 | 0.00 | 0.0 | A |
| B-A | 0.00 | 0.00 | 0.0 | A |
| C-AB | 0.00 | 0.00 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

## Main Results for each time segment

### 16:45-17:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 678 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 449 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 662 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 255 |  |  | 255 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 177 |  |  | 177 |  |  |  |

### 17:00-17:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 669 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 433 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 653 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 305 |  |  | 305 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 211 |  |  | 211 |  |  |  |

### 17:15-17:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 655 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 411 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 639 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 373 |  |  | 373 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 259 |  |  | 259 |  |  |  |

<pageno> Page 16</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:10:20 using Junctions 10 (10.0.3.1598)

## 17:30 - 17:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 655 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 411 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 639 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 373 |  |  | 373 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 259 |  |  | 259 |  |  |  |

## 17:45 - 18:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 669 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 433 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 653 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 305 |  |  | 305 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 211 |  |  | 211 |  |  |  |

## 18:00 - 18:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 0 | 678 | 0.000 | 0 | 0.0 | 0.000 | A |
| B-A | 0 | 449 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-AB | 0 | 662 | 0.000 | 0 | 0.0 | 0.000 | A |
| C-A | 255 |  |  | 255 |  |  |  |
| A-B | 0 |  |  | 0 |  |  |  |
| A-C | 177 |  |  | 177 |  |  |  |

9
```