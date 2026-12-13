import numpy as np
import xarray as xr


def calculate_monthly_mean(temperature):
    """Calculate a latitude-weighted spatial average for each month."""
    required_dims = {"time", "lat", "lon"}

    if not required_dims.issubset(temperature.dims):
        raise ValueError("Temperature must have time, lat, and lon dimensions.")

    weights = np.cos(np.deg2rad(temperature.lat))
    return temperature.weighted(weights).mean(
        dim=("lat", "lon"),
        skipna=True
    )


def calculate_annual_mean(monthly_temperature):
    """Calculate day-weighted annual average temperatures."""
    if "time" not in monthly_temperature.dims:
        raise ValueError("Temperature must have a time dimension.")

    days = monthly_temperature.time.dt.days_in_month
    numerator = (
        (monthly_temperature * days)
        .resample(time="YS")
        .sum(skipna=True)
    )
    denominator = (
        days.where(monthly_temperature.notnull())
        .resample(time="YS")
        .sum(skipna=True)
    )
    return numerator / denominator


def calculate_spatial_trend(annual_temperature):
    """Calculate linear temperature trends in degrees Celsius per decade."""
    if "year" not in annual_temperature.dims:
        raise ValueError("Annual temperature must have a year dimension.")

    result = annual_temperature.polyfit(
        dim="year",
        deg=1,
        skipna=True
    )
    return result["polyfit_coefficients"].sel(degree=1) * 10
