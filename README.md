# SimEdgeNet
Simulated Intelligent Edge–IoT–Cloud Task Offloading System
# SimEdgeNet: Intelligent Edge–IoT–Cloud Task Offloading System

This project simulates an Edge–IoT–Cloud environment to explore how
intelligent task offloading can improve system performance and reduce
energy usage in resource-constrained IoT devices.

Tech Focus
- IoT system architecture and data flow simulation  
- Edge-based decision making for latency & energy optimization  
- Cloud-assisted processing for higher accuracy  
- Experimental comparison of multiple strategies  

This work demonstrates my interest in networks, IoT, embedded systems,
and distributed intelligent systems — aligned with my research goals
for the Master’s in Computer Science.

---

Project Structure (work in progress)

 Key components to be added:
- Simulated sensors generating real-time data
- Edge node with intelligent decision logic
- Cloud node performing high-accuracy processing
- Experiment evaluation and visualization

---

 Developed independently as part of my MS CS application portfolio.

 ## System Overview

The system simulates three layers:

- **IoT Device Layer**: multiple virtual devices generating timestamped
  sensor data (temperature and CPU load).
- **Edge Layer**: an edge node that decides whether to process data
  locally or offload it to the cloud, based on device load and
  temperature.
- **Cloud Layer**: a simulated cloud node that performs more accurate
  processing at the cost of additional latency.

The goal is to study the trade-off between latency and (simulated)
energy cost for three strategies:
1. All processing at the edge  
2. All processing in the cloud  
3. Hybrid intelligent offloading (decision made at the edge)

## How to Run

1. Install dependencies:

   ```bash
   pip install pandas matplotlib


2. python -m simulation.run_experiment
