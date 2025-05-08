# Summary
As the junction analysis extends further, this section reiterates the methodology in place for studying base year scenarios with thorough checks regarding the network, demand set details, and errors.

<pageno> Page 38</pageno>

# Base 2034 + CD + PD, PM

## Data Errors and Warnings
No errors or warnings

## Junction Network

### Junctions

| Junction | Name | Junction type | Use circulating lanes | Arm order | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|
| 1 | Weatherhill Rd/Chapel Rd | Mini Rbt | Mini-roundabout |  | 1, 2, 3 | 8.92 | A |


### Junction Network
| Driving side | Lighting | Road surface | In London | Network delay (s) | Network LOS |
|---|---|---|---|---|---|
| Left | Normal/unknown | Normal/unknown |  | 8.92 | A |

## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| D4 | Base 2034 + CD + PD | PM | ONE HOUR | 16:45 | 18:15 | 15 |

Vehicle mix source: HV Percentages  
PCU Factor for a HV (PCU): 2.00

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road | ✓ |  | 392 | 100.000 |
| Redehall Road | ✓ |  | 469 | 100.000 |
| Weatherhill Road | ✓ |  | 395 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 275 | 117 |
| Redehall Road | 202 | 0 | 267 |
| Weatherhill Road | 103 | 292 | 0 |


## Vehicle Mix

### Heavy Vehicle Percentages

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 0 | 0 |
| Redehall Road | 10 | 10 | 10 |
| Weatherhill Road | 10 | 10 | 0 |

<pageno> Page 39</pageno>

# Results

## Results Summary for whole modelled period

| Arm | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| Chapel Road | 0.33 | 4.49 | 0.5 | A |
| Redehall Road | 0.57 | 10.21 | 1.4 | B |
| Weatherhill Road | 0.56 | 11.79 | 1.4 | B |


## Main Results for each time segment

### 16:45-17:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 295 | 218 | 1411 | 0.209 | 294 | 0.3 | 3.541 | A |
| Redehall Road | 353 | 88 | 930 | 0.380 | 350 | 0.7 | 6.799 | A |
| Weatherhill Road | 297 | 151 | 809 | 0.368 | 295 | 0.6 | 7.669 | A |

### 17:00-17:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 352 | 262 | 1370 | 0.257 | 352 | 0.4 | 3.890 | A |
| Redehall Road | 422 | 105 | 919 | 0.459 | 421 | 0.9 | 7.926 | A |
| Weatherhill Road | 355 | 181 | 793 | 0.448 | 354 | 0.9 | 9.010 | A |

### 17:15-17:30

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 432 | 320 | 1315 | 0.328 | 431 | 0.5 | 4.477 | A |
| Redehall Road | 516 | 129 | 904 | 0.571 | 514 | 1.4 | 10.104 | B |
| Weatherhill Road | 435 | 222 | 771 | 0.564 | 433 | 1.4 | 11.639 | B |

### 17:30-17:45

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 432 | 321 | 1314 | 0.329 | 432 | 0.5 | 4.489 | A |
| Redehall Road | 516 | 129 | 904 | 0.571 | 516 | 1.4 | 10.209 | B |
| Weatherhill Road | 435 | 222 | 771 | 0.564 | 435 | 1.4 | 11.789 | B |

### 17:45-18:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 352 | 264 | 1368 | 0.258 | 353 | 0.4 | 3.906 | A |
| Redehall Road | 422 | 105 | 919 | 0.459 | 424 | 0.9 | 8.027 | A |
| Weatherhill Road | 355 | 182 | 792 | 0.448 | 357 | 0.9 | 9.148 | A |

### 18:00-18:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 295 | 221 | 1409 | 0.210 | 295 | 0.3 | 3.560 | A |
| Redehall Road | 353 | 88 | 930 | 0.380 | 354 | 0.7 | 6.889 | A |
| Weatherhill Road | 297 | 153 | 808 | 0.368 | 298 | 0.6 | 7.790 | A |

<pageno> Page 40</pageno>

# Base 2034 + CD + PD + SCC, AM

## Data Errors and Warnings
No errors or warnings

## Junction Network

### Junctions

| Junction | Name | Junction type | Use circulating lanes | Arm order | Junction Delay (s) | Junction LOS |
|---|---|---|---|---|---|---|
| 1 | Weatherhill Rd/Chapel Rd | Mini Rbt | Mini-roundabout |  | 1, 2, 3 | 11.37 | B |

### Junction Network

| Driving side | Lighting | Road surface | In London | Network delay (s) | Network LOS |
|---|---|---|---|---|---|
| Left | Normal/unknown | Normal/unknown |  | 11.37 | B |


## Traffic Demand

### Demand Set Details

| ID | Scenario name | Time Period name | Traffic profile type | Start time (HH:mm) | Finish time (HH:mm) | Time segment length (min) |
|---|---|---|---|---|---|---|
| 10 | Base 2034 + CD + PD + SCC | AM | ONE HOUR | 07:45 | 09:15 | 15 |

| Vehicle mix source | PCU Factor for a HV (PCU) |
|---|---|
| HV Percentages | 2.00 |

### Demand overview (Traffic)

| Arm | Linked arm | Use O-D data | Average Demand (PCU/hr) | Scaling Factor (%) |
|---|---|---|---|---|
| Chapel Road |  | ✓ | 267 | 100.000 |
| Redehall Road |  | ✓ | 556 | 100.000 |
| Weatherhill Road |  | ✓ | 402 | 100.000 |

## Origin-Destination Data

### Demand (PCU/hr)

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 134 | 133 |
| Redehall Road | 228 | 0 | 328 |
| Weatherhill Road | 126 | 276 | 0 |

## Vehicle Mix

### Heavy Vehicle Percentages

| From | To |  |  |
|---|---|---|---|
|  | Chapel Road | Redehall Road | Weatherhill Road |
| Chapel Road | 0 | 0 | 0 |
| Redehall Road | 10 | 10 | 10 |
| Weatherhill Road | 10 | 10 | 0 |

<pageno> Page 41</pageno>

```markdown
# Results

## Results Summary for whole modelled period

| Arm | Max RFC | Max Delay (s) | Max Queue (PCU) | Max LOS |
|---|---|---|---|---|
| Chapel Road | 0.22 | 3.82 | 0.3 | A |
| Redehall Road | 0.69 | 14.07 | 2.3 | B |
| Weatherhill Road | 0.59 | 12.65 | 1.5 | B |

## Main Results for each time segment

### 07:45 - 08:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 201 | 206 | 1422 | 0.141 | 200 | 0.2 | 3.238 | A |
| Redehall Road | 419 | 100 | 923 | 0.454 | 415 | 0.9 | 7.750 | A |
| Weatherhill Road | 303 | 170 | 798 | 0.379 | 300 | 0.7 | 7.904 | A |

### 08:00 - 08:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 240 | 247 | 1383 | 0.174 | 240 | 0.2 | 3.462 | A |
| Redehall Road | 500 | 119 | 910 | 0.549 | 498 | 1.3 | 9.577 | A |
| Weatherhill Road | 361 | 204 | 780 | 0.463 | 360 | 0.9 | 9.407 | A |

### 08:15 - 08:30

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 294 | 302 | 1332 | 0.221 | 294 | 0.3 | 3.815 | A |
| Redehall Road | 612 | 146 | 893 | 0.686 | 608 | 2.3 | 13.719 | B |
| Weatherhill Road | 443 | 249 | 756 | 0.585 | 440 | 1.5 | 12.448 | B |

### 08:30 - 08:45

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 294 | 304 | 1330 | 0.221 | 294 | 0.3 | 3.820 | A |
| Redehall Road | 612 | 146 | 893 | 0.686 | 612 | 2.3 | 14.07 | B |
| Weatherhill Road | 443 | 251 | 755 | 0.586 | 443 | 1.5 | 12.65 | B |

### 08:45 - 09:00

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 240 | 250 | 1381 | 0.174 | 240 | 0.2 | 3.471 | A |
| Redehall Road | 500 | 120 | 910 | 0.549 | 504 | 1.4 | 9.843 | A |
| Weatherhill Road | 361 | 207 | 779 | 0.464 | 364 | 1.0 | 9.584 | A |

### 09:00 - 09:15

| Arm | Total Demand (PCU/hr) | Circulating flow (PCU/hr) | Capacity (PCU/hr) | RFC | Throughput (PCU/hr) | End queue (PCU) | Delay (s) | Unsignalised level of service |
|---|---|---|---|---|---|---|---|---|
| Chapel Road | 201 | 209 | 1420 | 0.142 | 201 | 0.2 | 3.248 | A |
| Redehall Road | 419 | 100 | 922 | 0.454 | 420 | 0.9 | 7.919 | A |
| Weatherhill Road | 303 | 172 | 797 | 0.380 | 304 | 0.7 | 8.044 | A |
```