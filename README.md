# Indiana Temperature Trends (1990–2025)

## Research question
How have average temperatures in Indiana changed between 1990 and 2025, and how do temperature trends vary across the state?

## Data
- **Source:** NOAA nClimGrid
- **Variable:** Average temperature (`tavg`)
- **Units:** Degrees Celsius (°C)
- **Region:** Indiana
- **Period:** January 1990–December 2025

Download the monthly nClimGrid NetCDF dataset from NOAA and place the file in this project folder. The notebook accepts either `nclimgrid-tavg.nc` or `nclimgrid-tavg (1).nc`. The data file is not included in this repository.

## Methods
The notebook uses Python, xarray, GeoPandas, and a Census state boundary to subset the Indiana region, mask grid cells to the state boundary, calculate latitude-weighted statewide monthly means, calculate day-weighted annual means, estimate linear trends, and map spatial trends. HAC-adjusted regression is used as a robustness check for possible autocorrelation.

Reusable calculations are implemented in `analysis_tools.py`:
1. `calculate_monthly_mean()` — latitude-weighted spatial mean for each month.
2. `calculate_annual_mean()` — day-weighted annual mean.
3. `calculate_spatial_trend()` — grid-cell trend in °C per decade.

## Main result
The estimated statewide trend is approximately **+0.245 °C per decade**. The ordinary regression p-value is approximately 0.04937, while the HAC-adjusted p-value is approximately 0.05478. Therefore, the positive estimated trend is borderline and is not statistically significant at the 5% level after the HAC adjustment.

## Project structure
```text
.
├── EAPS507_Indiana_Temperature_Project.ipynb
├── analysis_tools.py
├── requirements.txt
├── README.md
├── figures/
└── tests/
    └── test_analysis_tools.py
```

## Setup and run
1. Create and activate a Python environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Place the NOAA NetCDF file in this folder using one of the accepted filenames.
4. Open `EAPS507_Indiana_Temperature_Project.ipynb` and run all cells from top to bottom.
5. Run the automated tests:
   ```bash
   python -m pytest -v tests/test_analysis_tools.py
   ```

## Limitations
The analysis covers 1990–2025. Statistical significance is sensitive to the treatment of autocorrelation. The spatial analysis is also affected by the selected grid, geographic mask, and linear-trend assumption.
