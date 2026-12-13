import numpy as np
import pandas as pd
import pytest
import xarray as xr

from analysis_tools import (
    calculate_monthly_mean,
    calculate_annual_mean,
    calculate_spatial_trend,
)


def test_monthly_mean():
    data = xr.DataArray(
        np.full((1, 2, 2), 12.0),
        coords={
            "time": pd.date_range("2020-01-01", periods=1, freq="MS"),
            "lat": [38.0, 40.0],
            "lon": [-87.0, -86.0],
        },
        dims=["time", "lat", "lon"],
    )
    result = calculate_monthly_mean(data)
    assert np.isclose(result.item(), 12.0)


def test_annual_mean_day_weighting():
    dates = pd.date_range("2020-01-01", periods=3, freq="MS")
    data = xr.DataArray(
        [10.0, 20.0, 30.0],
        coords={"time": dates},
        dims=["time"],
    )
    result = calculate_annual_mean(data)
    expected = (10 * 31 + 20 * 29 + 30 * 31) / (31 + 29 + 31)
    assert np.isclose(result.item(), expected)


def test_invalid_annual_input():
    data = xr.DataArray([10, 20, 30])
    with pytest.raises(ValueError, match="time dimension"):
        calculate_annual_mean(data)


def test_vectorized_spatial_trend():
    years = np.arange(2000, 2005)
    values = np.array([
        [[10, 20]],
        [[11, 22]],
        [[12, 24]],
        [[13, 26]],
        [[14, 28]],
    ])
    data = xr.DataArray(
        values,
        coords={
            "year": years,
            "lat": [39.0],
            "lon": [-87.0, -86.0],
        },
        dims=["year", "lat", "lon"],
    )
    result = calculate_spatial_trend(data)
    np.testing.assert_allclose(result.values, [[10.0, 20.0]])
