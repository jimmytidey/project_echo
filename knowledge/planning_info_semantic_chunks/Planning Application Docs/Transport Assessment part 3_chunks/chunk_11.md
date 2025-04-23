# Summary
A new analysis of a mini roundabout module starts, covering a different location and encompassing traffic units, origin-destination data points, and a complete review of the network delay and level of service.

<pageno> Page 26</pageno>

# Base 2034 + CD + PD + SCC + 3FE, PM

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
| 1 | Proposed Site Access A | T-Junction | Two-way | Two-way | Two-way |  | 1.38 | A |

### Junction Network

| Driving side | Lighting | Network delay (s) | Network LOS |
|---|---|---|---|
| Left | Normal/unknown | 1.38 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| 8 | Base 2034 + CD + PD + SCC + 3FE | PM | ONE HOUR | 16:45 | 18:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |


### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road (S) |  | ✓ | 343 | 100.000 |
| Site Access |  | ✓ | 78 | 100.000 |
| Chapel Road (N) |  | ✓ | 390 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 91 | 252 |
| Site Access | 65 | 0 | 13 |
| Chapel Road (N) | 365 | 25 | 0 |


## Vehicle Mix

<pageno> Page 27</pageno>

```markdown
# TRL

## Heavy Vehicle Percentages

| From | To |
|---|---|
|  | Chapel Road (S) | Site Access | Chapel Road (N) |
| Chapel Road (S) | 0 | 10 | 10 |
| Site Access | 10 | 0 | 10 |
| Chapel Road (N) | 10 | 10 | 0 |

## Results

### Results Summary for whole modelled period

| Stream | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| B-C | 0.03 | 7.28 | 0.0 | A |
| B-A | 0.18 | 12.50 | 0.2 | B |
| C-AB | 0.06 | 5.03 | 0.1 | A |
| C-A |  |  |  |  |
| A-B |  |  |  |  |
| A-C |  |  |  |  |

### Main Results for each time segment

#### 16:45 - 17:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 10 | 598 | 0.016 | 10 | 0.0 | 6.731 | A |
| B-A | 49 | 437 | 0.112 | 48 | 0.1 | 10.177 | B |
| C-AB | 28 | 817 | 0.035 | 28 | 0.1 | 5.020 | A |
| C-A | 265 |  |  | 265 |  |  |  |
| A-B | 69 |  |  | 69 |  |  |  |
| A-C | 190 |  |  | 190 |  |  |  |


#### 17:00 - 17:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 12 | 582 | 0.020 | 12 | 0.0 | 6.944 | A |
| B-A | 58 | 417 | 0.140 | 58 | 0.2 | 11.049 | B |
| C-AB | 37 | 840 | 0.044 | 37 | 0.1 | 4.934 | A |
| C-A | 314 |  |  | 314 |  |  |  |
| A-B | 82 |  |  | 82 |  |  |  |
| A-C | 227 |  |  | 227 |  |  |  |

#### 17:15 - 17:30

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 14 | 558 | 0.026 | 14 | 0.0 | 7.276 | A |
| B-A | 72 | 388 | 0.184 | 71 | 0.2 | 12.480 | B |
| C-AB | 51 | 873 | 0.059 | 51 | 0.1 | 4.818 | A |
| C-A | 378 |  |  | 378 |  |  |  |
| A-B | 100 |  |  | 100 |  |  |  |
| A-C | 277 |  |  | 277 |  |  |  |
```

<pageno> Page 28</pageno>

# TRL

Generated on 27/09/2023 16:10:20 using Junctions 10 (10.0.3.1598)


## 17:30 - 17:45

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 14 | 558 | 0.026 | 14 | 0.0 | 7.278 | A |
| B-A | 72 | 388 | 0.184 | 72 | 0.2 | 12.500 | B |
| C-AB | 51 | 873 | 0.059 | 51 | 0.1 | 4.821 | A |
| C-A | 378 |  |  | 378 |  |  |  |
| A-B | 100 |  |  | 100 |  |  |  |
| A-C | 277 |  |  | 277 |  |  |  |


## 17:45 - 18:00

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 12 | 582 | 0.020 | 12 | 0.0 | 6.947 | A |
| B-A | 58 | 416 | 0.140 | 58 | 0.2 | 11.075 | B |
| C-AB | 37 | 840 | 0.044 | 37 | 0.1 | 4.936 | A |
| C-A | 314 |  |  | 314 |  |  |  |
| A-B | 82 |  |  | 82 |  |  |  |
| A-C | 227 |  |  | 227 |  |  |  |


## 18:00 - 18:15

| Stream | Total Demand (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|
| B-C | 10 | 598 | 0.016 | 10 | 0.0 | 6.735 | A |
| B-A | 49 | 437 | 0.112 | 49 | 0.1 | 10.216 | B |
| C-AB | 28 | 817 | 0.035 | 29 | 0.1 | 5.026 | A |
| C-A | 265 |  |  | 265 |  |  |  |
| A-B | 69 |  |  | 69 |  |  |  |
| A-C | 190 |  |  | 190 |  |  |  |


21

<pageno> Page 29</pageno>

# Junctions 10

## ARCADY 10 - Roundabout Module

Version: 10.0.3.1598
Copyright TRL Software Limited, 2021

For sales and distribution information, program advice and maintenance, contact TRL Software:
+44 (0)1344 379777 software@trl.co.uk trisoftware.com

The users of this computer program for the solution of an engineering problem are in no way relieved of their responsibility for the correctness of the solution

Filename: 23.09.18 - J2 Chapel Rd_Weatherhill Rd Mini Rbt.j10
Path: \\vtp-cloud\Projects\Rydon_5002\2001_Smallfield\Analysis\Modelling\23.09.18 - Junction Assessment
Report generation date: 27/09/2023 16:14:11

* Observed 2022, AM
* Observed 2022, PM
* Base 2034 + CD + PD, AM
* Base 2034 + CD + PD, PM
* Base 2034 + CD + PD + SCC, AM
* Base 2034 + CD + PD + SCC, PM

### Summary of junction performance

|  | AM | PM |
|---|---|---|
|  | Queue (PCU) | Delay (s) | RFC | LOS | Queue (PCU) | Delay (s) | RFC | LOS |
| **Observed 2022** |  |  |  |  |  |  |  |  |
| Chapel Road | 0.2 | 3.48 | 0.16 | A | 0.4 | 4.08 | 0.28 | A |
| Redehall Road | 1.3 | 9.35 | 0.55 | A | 1.0 | 8.42 | 0.49 | A |
| Weatherhill Road | 1.2 | 10.72 | 0.52 | B | 1.0 | 9.37 | 0.47 | A |
| **Base 2034 + CD + PD** |  |  |  |  |  |  |  |  |
| Chapel Road | 0.3 | 3.82 | 0.22 | A | 0.5 | 4.49 | 0.33 | A |
| Redehall Road | 1.8 | 11.54 | 0.63 | B | 1.4 | 10.21 | 0.57 | B |
| Weatherhill Road | 1.5 | 12.65 | 0.59 | B | 1.4 | 11.79 | 0.56 | B |
| **Base 2034 + CD + PD + SCC** |  |  |  |  |  |  |  |  |
| Chapel Road | 0.3 | 3.82 | 0.22 | A | 0.5 | 4.49 | 0.33 | A |
| Redehall Road | 2.3 | 14.07 | 0.69 | B | 1.8 | 11.74 | 0.62 | B |
| Weatherhill Road | 1.5 | 12.65 | 0.59 | B | 1.4 | 11.79 | 0.56 | B |

Values shown are the highest values encountered over all time segments. Delay is the maximum value of average delay per arriving vehicle.