"""
energy_kpi_analysis.py
----------------------
Simulated analysis of energy consumption and efficiency in an industrial facility.

The script:
    - Builds a small in-memory dataset (could later be replaced by a CSV)
    - Calculates total energy consumption
    - Compares energy per unit *before vs. after* heater installation
    - Prints a short business-oriented summary

This is a simplified example of how an analyst could reason about
energy efficiency improvements after a new heating system is installed.
"""

import pandas as pd

# Simulated daily data for one production line
data = [
    # BEFORE heater installation (heater_installed = 0)
    {"date": "2024-01-01", "line_id": "L1", "production_units": 800, "energy_kwh": 1200, "heater_installed": 0, "outside_temp_c": 5,  "downtime_minutes": 60},
    {"date": "2024-01-02", "line_id": "L1", "production_units": 750, "energy_kwh": 1180, "heater_installed": 0, "outside_temp_c": 4,  "downtime_minutes": 45},
    {"date": "2024-01-03", "line_id": "L1", "production_units": 790, "energy_kwh": 1210, "heater_installed": 0, "outside_temp_c": 3,  "downtime_minutes": 50},

    # AFTER heater installation (heater_installed = 1)
    {"date": "2024-01-04", "line_id": "L1", "production_units": 850, "energy_kwh": 1150, "heater_installed": 1, "outside_temp_c": 3,  "downtime_minutes": 30},
    {"date": "2024-01-05", "line_id": "L1", "production_units": 870, "energy_kwh": 1140, "heater_installed": 1, "outside_temp_c": 2,  "downtime_minutes": 20},
    {"date": "2024-01-06", "line_id": "L1", "production_units": 860, "energy_kwh": 1135, "heater_installed": 1, "outside_temp_c": 1,  "downtime_minutes": 25},
]

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])

print("📊 Raw energy dataset:")
print(df)

# Split before vs after
before = df[df["heater_installed"] == 0]
after = df[df["heater_installed"] == 1]

def energy_per_unit(frame: pd.DataFrame) -> float:
    return frame["energy_kwh"].sum() / frame["production_units"].sum()

before_epu = energy_per_unit(before)
after_epu = energy_per_unit(after)

total_energy_before = before["energy_kwh"].sum()
total_energy_after = after["energy_kwh"].sum()

avg_downtime_before = before["downtime_minutes"].mean()
avg_downtime_after = after["downtime_minutes"].mean()

# Simple savings estimate (lower is better)
savings_pct = (before_epu - after_epu) / before_epu * 100

print("\n✅ KPIs")
print(f"Energy per unit BEFORE installation : {before_epu:.2f} kWh/unit")
print(f"Energy per unit AFTER installation  : {after_epu:.2f} kWh/unit")
print(f"Estimated improvement               : {savings_pct:.1f}%")
print(f"Average downtime BEFORE (min/day)   : {avg_downtime_before:.1f}")
print(f"Average downtime AFTER (min/day)    : {avg_downtime_after:.1f}")

# Short business-style summary
print("\n📌 Summary for stakeholders:")
direction = "reduction" if savings_pct > 0 else "increase"
print(
    f"- After the new heating system installation, energy consumption per unit "
    f"shows an estimated {abs(savings_pct):.1f}% {direction}."
)
print(
    f"- Production output increased from {before['production_units'].mean():.0f} "
    f"to {after['production_units'].mean():.0f} units per day on average."
)
print(
    f"- Unplanned downtime dropped from ~{avg_downtime_before:.0f} to "
    f"~{avg_downtime_after:.0f} minutes per day, suggesting more stable operations."
)
