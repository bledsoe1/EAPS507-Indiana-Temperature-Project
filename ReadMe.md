
# Indiana Temperature Trends (1990–2025)

## Research Question

How have average temperatures in Indiana changed from 1990 to 2025? I also wanted to see if warming has been happening at about the same rate across the state.

## Data

- **Source:** NOAA nClimGrid
- **Variable:** Average temperature (`tavg`)
- **Units:** Degrees Celsius (°C)
- **Location:** Indiana
- **Time period:** January 1990–December 2025

I used monthly temperature data from NOAA's nClimGrid dataset. The NetCDF file is not included in this repository, so it needs to be downloaded separately and placed in the project folder.

The notebook accepted either of the filenames:
- `nclimgrid-tavg.nc`
- `nclimgrid-tavg (1).nc`

## Methods

I used Python and xarray to work with the temperature data. First, I selected Indiana from the larger dataset and used the state boundary to remove grid cells outside of Indiana.

After that, I calculated monthly and annual average temperatures. I also used latitude weighting when calculating the statewide averages so that differences in grid-cell area were taken into account.

I used linear regression to look at the overall temperature trend and created a map to compare trends in different parts of Indiana. I also used HAC-adjusted regression to check whether autocorrelation affected the statistical results.

The calculations are organized into three functions in `analysis_tools.py`:

1. `calculate_monthly_mean()` calculates the statewide monthly average temperature. (fig.1)
2. `calculate_annual_mean()` calculates the annual average using the number of days in each month. (fig.2)
3. `calculate_spatial_trend()` calculates the temperature trend for each grid cell in degrees Celsius per decade. (fig.3)

## Main Results

The estimated statewide temperature trend was about **+0.245°C per decade** between 1990 and 2025.

The ordinary regression p-value was 0.04937. After adjusting for autocorrelation with HAC standard errors, the p-value increased to 0.05478. This means the estimated trend is positive, but it does not meet the 5% statistical significance level after the adjustment.

The monthly results showed the expected seasonal pattern, with the lowest average temperatures in January and the highest in July.

The spatial map showed that temperatures increased across most of Indiana, although the amount of warming varied by location.

## Figures

The project includes three figures:

1. `figure1_annual_temperature.png` — Annual average temperature in Indiana from 1990 to 2025.
2. `figure2_monthly_temperature.png` — Average temperature for each month.
3. `figure3_spatial_trends.png` — Temperature trends across Indiana.

## Project Files

```text
EAPS507-Indiana-Temperature-Project/
EAPS507_Indiana_Temperature_Project.ipynb
analysis_tools.py
README.md
requirements.txt
figures/
figure1_annual_temperature.png
figure2_monthly_temperature.png
figure3_spatial_trends.png
tests/
test_analysis_tools.py
```

## Limitations

This project only looks at Indiana's temperatures from 1990 through 2025. The analysis uses a linear trend, so it does not capture every year-to-year change or possible nonlinear patterns.

The statistical results are also affected by autocorrelation. After using HAC standard errors, the trend was no longer statistically significant at the 5% level. Another limitation is that the spatial results depend on the resolution of the dataset and the state boundary used to select the grid cells.

A useful next step would be to compare Indiana's temperature trends with nearby states to see whether they have experienced similar changes.
