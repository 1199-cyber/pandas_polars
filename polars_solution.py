import polars as pl
df = pl.read_csv("data.csv", ignore_errors=True)

#Task 1:

print(df.head(5))
print("\n")
print("Numbers of rows and columns:")
print(df.shape)
print("\n")
print("Data type:")
print(df.schema)

#Task 2:

df_clean = df.with_columns(
    [
        pl.col("voltage_v").cast(pl.Float64, strict=False),
        pl.col("current_a").cast(pl.Float64, strict=False),
        pl.col("light_intensity_lux").cast(pl.Float64, strict=False),
        pl.col("power_w").cast(pl.Float64, strict=False),
        pl.col("lamp_distance_cm").cast(pl.Float64, strict=False),
        pl.col("angle_deg").cast(pl.Float64, strict=False),
        pl.col("room").str.strip_chars(),
        pl.col("weather").str.strip_chars(),
    ]
)
df_clean = df_clean.with_columns(
    [
        pl.when(pl.col("lamp_distance_cm") >= 0)
        .then(pl.col("lamp_distance_cm"))
        .otherwise(None),
        pl.when((pl.col("angle_deg") >= 0) & (pl.col("angle_deg") <= 90))
        .then(pl.col("angle_deg"))
        .otherwise(None),
    ]
)
df_clean = df_clean.unique()
df_clean = df_clean.with_columns(
    [
        pl.col("voltage_v").fill_null(pl.col("voltage_v").mean()),
        pl.col("current_a").fill_null(pl.col("current_a").mean()),
        pl.col("light_intensity_lux").fill_null(
            pl.col("light_intensity_lux").mean()
        ),
        pl.col("power_w").fill_null(pl.col("power_w").mean()),
        pl.col("lamp_distance_cm").fill_null(pl.col("lamp_distance_cm").mean()),
    ]
)
df_clean = df_clean.with_columns(
    pl.col("weather").replace({"suny": "sunny", "clody": "cloudy"})
)

#Task 3:

df_clean = df_clean.with_columns(
    (pl.col("voltage_v") * pl.col("current_a")).alias("power_calc")
)
df_analysis = df_clean.with_columns(
    (pl.col("power_w") - pl.col("power_calc")).abs().alias("difference")
)
average_diff = df_analysis["difference"].mean()

#Task 4:

angle_performance = (
    df_clean.group_by("angle_deg")
    .agg(pl.col("power_w").mean().alias("avg_power_w"))
    .sort("angle_deg")
)

#Task 5:

correlation_df = df_clean.select(
    pl.corr("light_intensity_lux", "power_w").alias("lux_power_correlation")
)

#Task 6:

environment_performance = (
    df_clean.group_by("room")
    .agg(
        [
            pl.col("power_w").mean().alias("avg_power_w"),
            pl.col("light_intensity_lux").mean().alias("avg_lux"),
        ]
    )
    .sort("avg_power_w", descending=True)
)

#Task 7:

best_conditions = df_clean.sort("power_w", descending=True).head(5)

#Task 8:

extreme_power = df_clean.filter(pl.col("power_w") > 4.0)
extreme_temp = df_clean.filter(pl.col("temperature_c") > 50.0)

#Task 9:

custom_analysis = (
    df_clean.filter((pl.col("room") == "Roof") & (pl.col("weather") == "sunny"))
    .group_by("angle_deg")
    .agg(pl.col("power_w").mean().alias("avg_roof_sunny_power"))
    .sort("angle_deg")
)

 
