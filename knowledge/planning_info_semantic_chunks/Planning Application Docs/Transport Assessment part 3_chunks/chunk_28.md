# Summary
Continuation of AM and PM scenarios, offering a comparison and results summary for the observed year, emphasizing traffic demand, arm geometry, and junction performance metrics.

<pageno> Page 94</pageno>

# Observed 2022, AM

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
| 1 | Chapel Road/Rookery Hill | T-Junction | Two-way | Two-way | Two-way |  | 1.88 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 1.88 | A |

## Arms

### Arms

| Arm | Name | Description | Arm type |
|---|---|---|---|
| A | Chapel Road |  | Major |
| B | Rookery Hill |  | Minor |
| C | Norman's Road |  | Major |

## Major Arm Geometry

| Arm | Width of carriageway (m) | Has kerbed central reserve | Has right-turn storage | Visibility for right turn (m) | Blocks? | Blocking queue (PCU) |
|---|---|---|---|---|---|---|
| Norman's Road | 9.00 |  |  | 24.6 | ✓ | 0.00 |
_Geometries for Arm C are measured opposite Arm B. Geometries for Arm A (if relevant) are measured opposite Arm D._

## Minor Arm Geometry

| Minor arm | Arm type | Width at give-way (m) | Width at 5m (m) | Width at 10m (m) | Width at 15m (m) | Width at 20m (m) | Estimate flare length | Flare length (PCU) | Visibility to left (m) | Visibility to right (m) |
|---|---|---|---|---|---|---|---|---|---|---|
| Rookery Hill | One lane plus flare | 9.40 | 3.40 | 2.90 | 2.90 | 2.90 | ✓ | 1.00 | 123 | 176 |

## Slope / Intercept / Capacity

### Priority Intersection Slopes and Intercepts

| Stream | Intercept (PCU/hr) | Slope for A-B | Slope for B-A | Slope for AC | Slope for C-A | Slope for C-B |
|---|---|---|---|---|---|---|
| B-C | 634 | 0.120 | 0.304 | 0.191 | 0.435 |  |
| C-B | 838 | 0.134 | 0.339 |  |  |  |
| C-B | 629 | 0.254 | 0.254 |  |  |  |

_The slopes and intercepts shown above include custom intercept adjustments only._
_Streams may be combined, in which case capacity will be adjusted._
_Values are shown for the first time segment only; they may differ for subsequent time segments._

<pageno> Page 95</pageno>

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
| Chapel Road |  | ✓ | 295 | 120.000 |
| Rookery Hill |  | ✓ | 97 | 120.000 |
| Norman's Road |  | ✓ | 60 | 120.000 |

## Origin-Destination Data

Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Rookery Hill | Norman's Road |
| Chapel Road | 0 | 217 | 78 |
| Rookery Hill | 95 | 0 | 2 |
| Norman's Road | 57 | 3 | 0 |

## Vehicle Mix

Heavy Vehicle Percentages

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Rookery Hill | Norman's Road |
| Chapel Road | 0 | 10 | 10 |
| Rookery Hill | 10 | 0 | 10 |
| Norman's Road | 10 | 10 | 0 |


# Results

## Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.00 | 943 | 0.0 | A |
| B-A | 0.19 | 8.60 | 0.2 | A |
| C-AB | 0.01 | 6.75 | 0.0 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

<pageno> Page 96</pageno>

# Main Results for each time segment

Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)

## 07:45-08:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 770 | 0.002 | 1 | 0.0 | 5.153 | A |
| B-A | 72 | 587 | 0.122 | 71 | 0.2 | 7.668 | A |
| C-AB | 2 | 602 | 0.004 | 2 | 0.0 | 6.608 | A |
| C-A | 43 |  |  | 43 |  |  |  |
| A-B | 163 |  |  | 163 |  |  |  |
| A-C | 59 |  |  | 59 |  |  |  |

## 08:00-08:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 755 | 0.002 | 2 | 0.0 | 5.254 | A |
| B-A | 85 | 578 | 0.148 | 85 | 0.2 | 8.038 | A |
| C-AB | 3 | 597 | 0.005 | 3 | 0.0 | 6.669 | A |
| C-A | 51 |  |  | 51 |  |  |  |
| A-B | 195 |  |  | 195 |  |  |  |
| A-C | 70 |  |  | 70 |  |  |  |

## 08:15-08:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 735 | 0.003 | 2 | 0.0 | 5.405 | A |
| B-A | 105 | 565 | 0.185 | 104 | 0.2 | 8.588 | A |
| C-AB | 4 | 590 | 0.006 | 4 | 0.0 | 6.754 | A |
| C-A | 62 |  |  | 62 |  |  |  |
| A-B | 239 |  |  | 239 |  |  |  |
| A-C | 86 |  |  | 86 |  |  |  |

## 08:30-08:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 735 | 0.003 | 2 | 0.0 | 5.406 | A |
| B-A | 105 | 565 | 0.185 | 105 | 0.2 | 8.597 | A |
| C-AB | 4 | 590 | 0.006 | 4 | 0.0 | 6.754 | A |
| C-A | 62 |  |  | 62 |  |  |  |
| A-B | 239 |  |  | 239 |  |  |  |
| A-C | 86 |  |  | 86 |  |  |  |

## 08:45-09:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 755 | 0.002 | 2 | 0.0 | 5.255 | A |
| B-A | 85 | 578 | 0.148 | 86 | 0.2 | 8.050 | A |
| C-AB | 3 | 597 | 0.005 | 3 | 0.0 | 6.672 | A |
| C-A | 51 |  |  | 51 |  |  |  |
| A-B | 195 |  |  | 195 |  |  |  |
| A-C | 70 |  |  | 70 |  |  |  |

<pageno> Page 97</pageno>

```markdown
# TRL

Generated on 27/09/2023 16:29:48 using Junctions 10 (10.0.3.1598)

## 09:00 - 09:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 2 | 770 | 0.002 | 2 | 0.0 | 5.157 | A |
| B-A | 72 | 587 | 0.122 | 72 | 0.2 | 7.690 | A |
| C-AB | 2 | 602 | 0.004 | 2 | 0.0 | 6.611 | A |
| C-A | 43 |  |  | 43 |  |  |  |
| A-B | 163 |  |  | 163 |  |  |  |
| A-C | 59 |  |  | 59 |  |  |  |
```