import pandas as pd
import numpy as np
df = pd.read_csv("data.csv")

#Task 1
pd.set_option('display.max_columns', None)
print(df.head())
print("\n")
print(df.info())
print("Number or rows :", len(df))
print("Number of columns:", len(df.columns))

#Task 2

if "timestamp" in df.columns:
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
numeric_cols = [
    "voltage_v",
    "current_a",
    "light_intensity_lux",
    "power_w",
    "distance",
    "angle_deg",
]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
for col in ["power_w", "distance", "voltage_v", "current_a", "light_intensity_lux"]:
    if col in df.columns:
        df.loc[df[col] < 0, col] = np.nan
if "angle_deg" in df.columns:
    df.loc[
        (df["angle_deg"] > 90) | (df["angle_deg"] < 0), "angle_deg"
    ] = np.nan
df = df.drop_duplicates()
for col in numeric_cols:
    if col in df.columns:
        df[col] = df[col].fillna(df[col].mean())
for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].astype(str).str.strip()
typo_map = {"suny": "sunny", "clody": "cloudy", "Roof ": "Roof"}
df = df.replace(typo_map)

#Task 3

df["power_calc"] = df["voltage_v"] * df["current_a"]
df["power_diff"] = (df["power_w"] - df["power_calc"]).abs()

#Task 4

angle_performance = df.groupby("angle_deg")["power_w"].mean().reset_index()

print("\nAverage power generated at each angle:\n")
print(angle_performance.to_string(index=False))
print("\n")

#Task 5

correlation_matrix = np.corrcoef(
    df["light_intensity_lux"], df["power_w"]
)
lux_power_corr = correlation_matrix[0, 1]
print(
    f"Correlation coefficient (Light Intensity vs Power): {lux_power_corr:.4f}"
)
print("\n")


#Task 6

env_column = "weather" 
env_performance = df.groupby(env_column)["power_w"].mean().reset_index()
print("Average power by weather:")
print(env_performance.to_string(index=False))
print("\n")

#Task 7

highest_power = df["power_w"].max()
print("The maximum power generated was:")
print(highest_power)
print(" Watts")
print("\n")
best_row = df[df["power_w"] == highest_power]
print("The best setup parameters are:")
print(best_row[["angle_deg", "light_intensity_lux", "power_w"]])

#Task 8

highest_lux = df["light_intensity_lux"].max()
highest_power = df["power_w"].max()
print(f"Suspiciously high Light Intensity found: {highest_lux} lux")
print(f"Suspiciously high Power found: {highest_power} Watts")
print("\n")
weird_angles = df[(df["angle_deg"] > 90) | (df["angle_deg"] < 0)]
print(f"Number of rows with illegal angles: {len(weird_angles)}")

#Task 9
    
filtered_data = df[(df["weather"] == "sunny") & (df["angle_deg"] < 45)]
target_avg_power = filtered_data["power_w"].mean()
print("\nAverage power under optimal conditions (Sun + Low Angle):")
print(f"{target_avg_power:.2f} Watts")


