# Summary
Analysis extends to the junction performance including vehicle mix percentages and traffic demand predictions for observed year PM scenarios, ensuring comprehensive understanding of future junction functioning.

<pageno> Page 106</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)

## 17:30 - 17:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 568 | 0.006 | 3 | 0.0 | 7.011 | A |
| B-A | 310 | 577 | 0.538 | 310 | 1.3 | 14.830 | B |
| C-AB | 4 | 628 | 0.006 | 4 | 0.0 | 6.339 | A |
| C-A | 80 |  |  | 80 |  |  |  |
| A-B | 144 |  |  | 144 |  |  |  |
| A-C | 73 |  |  | 73 |  |  |  |

## 17:45 - 18:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 3 | 649 | 0.004 | 3 | 0.0 | 6.133 | A |
| B-A | 254 | 588 | 0.431 | 255 | 0.9 | 11.969 | B |
| C-AB | 3 | 628 | 0.005 | 3 | 0.0 | 6.337 | A |
| C-A | 65 |  |  | 65 |  |  |  |
| A-B | 118 |  |  | 118 |  |  |  |
| A-C | 59 |  |  | 59 |  |  |  |

## 18:00 - 18:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 696 | 0.003 | 2 | 0.0 | 5.705 | A |
| B-A | 212 | 595 | 0.357 | 213 | 0.6 | 10.398 | B |
| C-AB | 2 | 628 | 0.004 | 2 | 0.0 | 6.330 | A |
| C-A | 55 |  |  | 55 |  |  |  |
| A-B | 99 |  |  | 99 |  |  |  |
| A-C | 50 |  |  | 50 |  |  |  |

15
```

<pageno> Page 107</pageno>

# Base 2034 + CD + PD + SCC, AM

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
| D5 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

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

<pageno> Page 108</pageno>

```markdown
# TRL
###### *Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)*

## Heavy Vehicle Percentages

| From | To | Chapel Road | Rookery Hill | Norman's Road |
|---|---|---|---|---|
| Chapel Road |  | 0 | 10 | 10 |
| Rookery Hill |  | 10 | 0 | 10 |
| Norman's Road |  | 10 | 10 | 0 |

## Results

### Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.00 | 5.53 | 0.0 | A |
| B-A | 0.22 | 9.08 | 0.3 | A |
| C-AB | 0.01 | 6.86 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

### Main Results for each time segment

#### 07:45 - 08:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 760 | 0.002 | 1 | 0.0 | 5.223 | A |
| B-A | 83 | 581 | 0.142 | 82 | 0.2 | 7.920 | A |
| C-AB | 2 | 595 | 0.004 | 2 | 0.0 | 6.681 | A |
| C-A | 46 |  |  | 46 |  |  |  |
| A-B | 194 |  |  | 194 |  |  |  |
| A-C | 62 |  |  | 62 |  |  |  |

#### 08:00 - 08:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 743 | 0.002 | 2 | 0.0 | 5.345 | A |
| B-A | 99 | 571 | 0.173 | 99 | 0.2 | 8.376 | A |
| C-AB | 3 | 589 | 0.005 | 3 | 0.0 | 6.758 | A |
| C-A | 55 |  |  | 55 |  |  |  |
| A-B | 232 |  |  | 232 |  |  |  |
| A-C | 75 |  |  | 75 |  |  |  |

#### 08:15 - 08:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 718 | 0.003 | 2 | 0.0 | 5.533 | A |
| B-A | 121 | 557 | 0.217 | 121 | 0.3 | 9.067 | A |
| C-AB | 4 | 581 | 0.006 | 4 | 0.0 | 6.864 | A |
| C-A | 67 |  |  | 67 |  |  |  |
| A-B | 284 |  |  | 284 |  |  |  |
| A-C | 91 |  |  | 91 |  |  |  |
```

<pageno> Page 109</pageno>

```markdown
# TRL

###### Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)

## 08:30-08:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 718 | 0.003 | 2 | 0.0 | 5.534 | A |
| B-A | 121 | 557 | 0.217 | 121 | 0.3 | 9.079 | A |
| C-AB | 4 | 581 | 0.006 | 4 | 0.0 | 6.864 | A |
| C-A | 67 |  |  | 67 |  |  |  |
| A-B | 284 |  |  | 284 |  |  |  |
| A-C | 91 |  |  | 91 |  |  |  |

## 08:45-09:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 742 | 0.002 | 2 | 0.0 | 5.347 | A |
| B-A | 99 | 571 | 0.173 | 99 | 0.2 | 8.395 | A |
| C-AB | 3 | 589 | 0.005 | 3 | 0.0 | 6.758 | A |
| C-A | 55 |  |  | 55 |  |  |  |
| A-B | 232 |  |  | 232 |  |  |  |
| A-C | 75 |  |  | 75 |  |  |  |

## 09:00-09:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 759 | 0.002 | 2 | 0.0 | 5.228 | A |
| B-A | 83 | 581 | 0.142 | 83 | 0.2 | 7.950 | A |
| C-AB | 2 | 595 | 0.004 | 2 | 0.0 | 6.684 | A |
| C-A | 46 |  |  | 46 |  |  |  |
| A-B | 194 |  |  | 194 |  |  |  |
| A-C | 62 |  |  | 62 |  |  |  |
```