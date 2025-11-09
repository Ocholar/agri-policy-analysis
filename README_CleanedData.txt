README: CLEANED DATASET DOCUMENTATION
================================================================================
File: LSMS_survey_cleaned.csv
Date: November 9, 2025
Analyst: Agricultural Policy Analyst

DATASET SUMMARY
================================================================================
Original records: 195,152
Cleaned records: 147,384
Retention rate: 75.5%
Time period: 2010-2018
Countries: 8 (Ethiopia, Malawi, Niger, Nigeria, Tanzania, Uganda, Mali, Togo)
Regions: 788 Level-1 administrative units

DATA CLEANING STEPS
================================================================================
1. Removed 42,947 records with missing GPS-based yield or GPS area data
   - Ensures all records have accurate GPS measurements for yield calculation
   
2. Filtered 1 plot with GPSArea_ha > 100 hectares
   - Removes likely measurement errors (plots > 100 ha are unrealistic for smallholders)
   
3. Removed 0 records with zero or negative yields
   - No such records found in the dataset
   
4. Removed 4,820 extreme yield outliers using IQR method (3x IQR by crop type)
   - Filters statistical outliers that could skew regional averages
   - Applied separately for each crop type to account for crop-specific yield ranges
   
5. Standardized crop names (title case, trimmed whitespace)
   - Ensures consistency: "maize", "Maize", " MAIZE " → "Maize"
   
6. Merged with spatial lookup tables to add region and country names
   - Added L1_NAME (region name) and L0_NAME (country name) columns
   - Example: L1_GID "L1UGA1234" → "Jinja, Uganda"

KEY VARIABLES
================================================================================
- Country: Country name
- L0_NAME: Country name (from spatial lookup)
- L1_NAME: Region name (Level-1 administrative unit)
- L1_GID: Geographic ID code for Level-1 region
- Crop: Standardized crop name (title case)
- YieldUsingGPS_ton_ha_: Yield calculated using GPS-measured area (ton/ha)
- GPSArea_ha_: GPS-measured plot area (hectares)
- ReportedArea_ha_: Farmer-reported plot area (hectares)
- prcCrop: Percentage of plot planted to this crop (100 = monocrop, <100 = intercrop)
- AgYearStart: Agricultural year start
- AgYearEnd: Agricultural year end

DATA QUALITY NOTES
================================================================================
1. GPS measurements are more reliable than farmer-reported areas
   - 31.1% of plots show GPS area > 20% larger than farmer-reported area
   - Use YieldUsingGPS_ton_ha_ for policy analysis

2. Regional coverage varies
   - Ethiopia: 25,906 plots (largest sample)
   - Malawi: 46,311 plots
   - Niger: 10,167 plots
   - Limited coverage in West Africa

3. Crop-specific sample sizes
   - Cereals dominate: 115,498 plots (78%)
   - Legumes: 19,023 plots (13%)
   - Roots/Tubers: 9,270 plots (6%)

USAGE RECOMMENDATIONS
================================================================================
1. Use YieldUsingGPS_ton_ha_ for yield analysis (more accurate than farmer-reported)
2. Filter by region (L1_NAME) for geographic analysis
3. Include country name when reporting regions: "Jinja, Uganda" not just "Jinja"
4. Consider sample size when analyzing regional patterns (minimum 50 plots recommended)
5. Account for intercropping using prcCrop variable

CITATION
================================================================================
Geyman, E.C., Ferris, A., Sahajpal, R., Anderson, W., Lee, D., and Hausmann, N. 
2025. An Africa-wide agricultural production database to support policy and 
satellite-based measurement systems. Scientific Data. 12(1), p.1087.

CONTACT
================================================================================
For questions about this cleaned dataset, please contact the analysis team.
