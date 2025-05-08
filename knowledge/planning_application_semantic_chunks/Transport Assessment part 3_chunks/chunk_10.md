# Summary
Further comprehensive analysis ensues, this time focusing on the 'Base 2034 + CD + PD + SCC, PM' scenario, and once again covering all aspects of traffic demand and stream results.

<pageno> Page 22</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:10:20 using Junctions 10 (10.0.3.1598)

## 17:30 - 17:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 14 | 582 | 0.025 | 14 | 0.0 | 6.970 | A |
| B-A | 30 | 392 | 0.076 | 30 | 0.1 | 10.917 | B |
| C-AB | 51 | 882 | 0.058 | 51 | 0.1 | 4.766 | A |
| C-A | 379 |  |  | 379 |  |  |  |
| A-B | 59 |  |  | 59 |  |  |  |
| A-C | 277 |  |  | 277 |  |  |  |

## 17:45 - 18:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 12 | 599 | 0.019 | 12 | 0.0 | 6.739 | A |
| B-A | 24 | 420 | 0.058 | 24 | 0.1 | 10.017 | B |
| C-AB | 37 | 847 | 0.043 | 37 | 0.1 | 4.887 | A |
| C-A | 314 |  |  | 314 |  |  |  |
| A-B | 49 |  |  | 49 |  |  |  |
| A-C | 227 |  |  | 227 |  |  |  |

## 18:00 - 18:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 10 | 612 | 0.016 | 10 | 0.0 | 6.580 | A |
| B-A | 20 | 440 | 0.046 | 20 | 0.1 | 9.447 | A |
| C-AB | 28 | 823 | 0.034 | 28 | 0.1 | 4.981 | A |
| C-A | 265 |  |  | 265 |  |  |  |
| A-B | 41 |  |  | 41 |  |  |  |
| A-C | 190 |  |  | 190 |  |  |  |
```

<pageno> Page 23</pageno>

# Base 2034 + CD + PD + SCC + 3FE, AM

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
| 1 | Proposed Site Access A | T-Junction | Two-way | Two-way | Two-way |  | 5.08 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 5.08 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D7 | Base 2034 + CD + PD + SCC + 3FE | AM | ONE HOUR | 07:45 | 08:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  | ✓ | 493 | 100.000 |
| Site Access |  | ✓ | 222 | 100.000 |
| Chapel Road (N) |  | ✓ | 219 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |
|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 158 | 335 |
| Site Access | 195 | 0 | 27 |
| Chapel Road (N) | 210 | 9 | 0 |

## Vehicle Mix

<pageno> Page 24</pageno>

# Heavy Vehicle Percentages

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 10 | 10 |
| Site Access | 10 | 0 | 10 |
| Chapel Road (N) | 10 | 10 | 0 |

# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.07 | 10.79 | 0.1 | B |
| B-A | 0.55 | 22.47 | 1.3 | C |
| C-AB | 0.02 | 5.63 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

## Main Results for each time segment

### 07:45 - 08:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 20 | 524 | 0.039 | 20 | 0.0 | 7.858 | A |
| B-A | 147 | 439 | 0.335 | 145 | 0.5 | 13.369 | B |
| C-AB | 8 | 713 | 0.012 | 8 | 0.0 | 5.623 | A |
| C-A | 156 |  |  | 156 |  |  |  |
| A-B | 119 |  |  | 119 |  |  |  |
| A-C | 252 |  |  | 252 |  |  |  |

### 08:00 - 08:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 24 | 479 | 0.051 | 25 | 0.1 | 8.716 | A |
| B-A | 175 | 419 | 0.418 | 174 | 0.8 | 16.15 | C |
| C-AB | 11 | 715 | 0.015 | 11 | 0.0 | 5.622 | A |
| C-A | 186 |  |  | 186 |  |  |  |
| A-B | 142 |  |  | 142 |  |  |  |
| A-C | 301 |  |  | 301 |  |  |  |

### 08:15 - 08:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 30 | 400 | 0.074 | 30 | 0.1 | 10.70 | B |
| B-A | 215 | 390 | 0.550 | 213 | 1.3 | 22.01 | C |
| C-AB | 15 | 720 | 0.020 | 15 | 0.0 | 5.615 | A |
| C-A | 226 |  |  | 226 |  |  |  |
| A-B | 174 |  |  | 174 |  |  |  |
| A-C | 369 |  |  | 369 |  |  |  |

<pageno> Page 25</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:10:20 using Junctions 10 (10.0.3.1598)

## 08:30-08:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 30 | 397 | 0.075 | 30 | 0.1 | 10.785 | A |
| B-A | 215 | 390 | 0.550 | 215 | 1.3 | 22.472 | C |
| C-AB | 15 | 720 | 0.020 | 15 | 0.0 | 5.618 | A |
| C-A | 226 |  |  | 226 |  |  |  |
| A-B | 174 |  |  | 174 |  |  |  |
| A-C | 369 |  |  | 369 |  |  |  |

## 08:45-09:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 24 | 475 | 0.051 | 24 | 0.1 | 8.780 | A |
| B-A | 175 | 419 | 0.419 | 177 | 0.8 | 16.543 | C |
| C-AB | 11 | 715 | 0.015 | 11 | 0.0 | 5.625 | A |
| C-A | 186 |  |  | 186 |  |  |  |
| A-B | 142 |  |  | 142 |  |  |  |
| A-C | 301 |  |  | 301 |  |  |  |

## 09:00-09:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 20 | 521 | 0.039 | 20 | 0.0 | 7.903 | A |
| B-A | 147 | 439 | 0.335 | 148 | 0.6 | 13.658 | B |
| C-AB | 9 | 713 | 0.012 | 9 | 0.0 | 5.625 | A |
| C-A | 156 |  |  | 156 |  |  |  |
| A-B | 119 |  |  | 119 |  |  |  |
| A-C | 252 |  |  | 252 |  |  |  |

18
```