# industrial-energy-analytics
Analytics project focused on energy consumption and efficiency in industrial facilities, comparing before/after heating system improvements.



# industrial-energy-analytics

This repository explores **energy consumption and efficiency** in an industrial setting, inspired by real-world factory and warehouse environments.

The goal is to simulate a simple dataset and show how an analyst could:

- Track total energy consumption (kWh)
- Compare **before vs. after** a new heating system installation
- Calculate **energy per production unit**
- Estimate potential **energy savings (%)** and performance improvements
Note: All data in this project is simulated. The structure is realistic, but no real customer or company data is used.

### Planned dataset columns (`sample_energy_data`)

| Column           | Type       | Description                                  |
|------------------|------------|----------------------------------------------|
| date             | date       | Day of the observation                       |
| line_id          | string     | Production line or zone ID                   |
| production_units | int        | Units produced on that day                   |
| energy_kwh       | float      | Total energy consumed (kWh)                  |
| heater_installed | int (0/1)  | 0 = before new system, 1 = after installation|
| outside_temp_c   | float      | Outside temperature (°C), for context        |
| downtime_minutes | int        | Unplanned downtime in minutes                |

The first Python script will:

Build a small in-memory dataset 

Calculate:
Total energy consumption
Average energy per production unit
Comparison of before vs. after heater installation
Simple estimated savings in %

```bash
cd python
pip install pandas
python3 energy_kpi_analysis.py
```

