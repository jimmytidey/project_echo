# Summary
Introduction to scenarios for the base year of 2034, detailing the AM period's traffic performance, with a focus on vehicle mix percentages and traffic demand over different time segments.

<pageno> Page 98</pageno>

# Observed 2022, PM

## Data Errors and Warnings

| Severity | Area | Item | Description |
|---|---|---|---|
| Warning | Minor arm flare | Rookery Hill - Minor arm geometry | Is flare very short? Estimated flare length is zero but has been increased to 1 because a zero flare length is not allowed. |
| Warning | Minor arm visibility to right | Rookery Hill - Minor arm geometry | Visibility to right expected to have two components if the arm has two lanes, or two lanes in a flared section. |
| Warning | Major arm width | Norman's Road - Major arm geometry | For two-way major roads, please interpret results with caution if the total major carriageway width is less than 6m. |

## Junction Network

### Junctions

| Junction | Name | Junction type | Arm A Direction | Arm B Direction | Arm C Direction | Use circulating lanes | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|---|---|
| 1 | Chapel Road/Rookery Hill | T-Junction | Two-way | Two-way | Two-way |  | 6.22 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 6.22 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D2 | Observed 2022 | PM | ONE HOUR | 16:45 | 18:15 | 15 |

Vehicle mix source: HV Percentages

PCU Factor for a HV (PCU): 2.00

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road |  | ✓ | 173 | 100.000 |
| Rookery Hill | ✓ |  | 243 | 100.000 |
| Norman's Road | ✓ |  | 71 | 100.000 |


## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Rookery Hill | Norman's Road |
| Chapel Road | 0 | 111 | 62 |
| Rookery Hill | 240 | 0 | 3 |
| Norman's Road | 68 | 3 | 0 |

## Vehicle Mix

<pageno> Page 99</pageno>

```markdown
# TRL

## Heavy Vehicle Percentages

| From | To | Chapel Road | Rookery Hill | Norman's Road |
|---|---|---|---|---|
| Chapel Road |  | 0 | 10 | 10 |
| Rookery Hill |  | 10 | 0 | 10 |
| Norman's Road |  | 10 | 10 | 0 |

# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.01 | 6.29 | 0.0 | A |
| B-A | 0.45 | 12.45 | 0.9 | B |
| C-AB | 0.01 | 6.31 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

## Main Results for each time segment

### 16:45 - 17:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 727 | 0.003 | 2 | 0.0 | 5.466 | A |
| B-A | 181 | 599 | 0.302 | 179 | 0.5 | 9.395 | A |
| C-AB | 2 | 630 | 0.004 | 2 | 0.0 | 6.310 | A |
| C-A |  |  |  |  |  |  |  |
| A-B | 84 |  |  | 84 |  |  |  |
| A-C | 47 |  |  | 47 |  |  |  |

### 17:00 - 17:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 692 | 0.004 | 3 | 0.0 | 5.746 | A |
| B-A | 216 | 592 | 0.365 | 215 | 0.6 | 10.498 | B |
| C-AB | 3 | 630 | 0.005 | 3 | 0.0 | 6.311 | A |
| C-A | 61 |  |  | 61 |  |  |  |
| A-B | 100 |  |  | 100 |  |  |  |
| A-C | 56 |  |  | 56 |  |  |  |


### 17:15 - 17:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 634 | 0.005 | 3 | 0.0 | 6.273 | A |
| B-A | 264 | 582 | 0.454 | 263 | 0.9 | 12.365 | B |
| C-AB | 4 | 631 | 0.006 | 4 | 0.0 | 6.311 | A |
| C-A | 74 |  |  | 74 |  |  |  |
| A-B | 122 |  |  | 122 |  |  |  |
| A-C | 68 |  |  | 68 |  |  |  |
```

<pageno> Page 100</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)

## 17:30 - 17:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 633 | 0.005 | 3 | 0.0 | 6.285 | A |
| B-A | 264 | 582 | 0.454 | 264 | 0.9 | 12.445 | B |
| C-AB | 4 | 631 | 0.006 | 4 | 0.0 | 6.314 | A |
| C-A | 74 |  |  | 74 |  |  |  |
| A-B | 122 |  |  | 122 |  |  |  |
| A-C | 68 |  |  | 68 |  |  |  |

## 17:45 - 18:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 690 | 0.004 | 3 | 0.0 | 5.761 | A |
| B-A | 216 | 592 | 0.365 | 217 | 0.6 | 10.592 | B |
| C-AB | 3 | 630 | 0.005 | 3 | 0.0 | 6.311 | A |
| C-A | 61 |  |  | 61 |  |  |  |
| A-B | 100 |  |  | 100 |  |  |  |
| A-C | 56 |  |  | 56 |  |  |  |

## 18:00 - 18:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 725 | 0.003 | 2 | 0.0 | 5.480 | A |
| B-A | 181 | 599 | 0.302 | 181 | 0.5 | 9.506 | A |
| C-AB | 2 | 630 | 0.004 | 2 | 0.0 | 6.313 | A |
| C-A | 51 |  |  | 51 |  |  |  |
| A-B | 84 |  |  | 84 |  |  |  |
| A-C | 47 |  |  | 47 |  |  |  |
```

<pageno> Page 101</pageno>

# Base 2034 + CD + PD, AM

## Data Errors and Warnings

| Severity | Area | Item | Description |
|---|---|---|---|
| Warning | Minor arm flare | Rookery Hill - Minor arm geometry | Is flare very short? Estimated flare length is zero but has been increased to 1 because a zero flare length is not allowed. |
| Warning | Minor arm visibility to right | Rookery Hill - Minor arm geometry | Visibility to right expected to have two components if the arm has two lanes, or two lanes in a flared section. |
| Warning | Major arm width | Norman's Road - Major arm geometry | For two-way major roads, please interpret results with caution if the total major carriageway width is less than 6m. |

## Junction Network

### Junctions

| Junction | Name | Junction type | Arm A Direction | Arm B Direction | Arm C Direction | Use circulating lanes | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|---|---|
| 1 | Chapel Road/Rookery Hill | T-Junction | Two-way | Two-way | Two-way |  | 2.00 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 2.00 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D3 | Base 2034 + CD + PD | AM | ONE HOUR | 07:45 | 09:15 | 15 |

Vehicle mix source: HV Percentages

PCU Factor for a HV (PCU): 2.00

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road |  | ✓ | 341 | 100.000 |
| Rookery Hill | ✓ |  | 112 | 100.000 |
| Norman's Road | ✓ |  | 64 | 100.000 |


## Origin-Destination Data

### Demand (PCU/hr)

| From | To | Chapel Road | Rookery Hill | Norman's Road |
|---|---|---|---|---|
| Chapel Road |  | 0 | 258 | 83 |
| Rookery Hill |  | 110 | 0 | 2 |
| Norman's Road |  | 61 | 3 | 0 |

## Vehicle Mix