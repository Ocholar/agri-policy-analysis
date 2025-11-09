# Input Use Efficiency & Climate Vulnerability in African Agriculture

A comprehensive data-driven policy analysis of agricultural productivity and climate resilience across 8 African countries, based on 147,384 farmer survey records from the GROW-Africa LSMS database.

## 📊 Project Overview

This project analyzes two critical policy questions:

1. **Input Use Efficiency:** How effectively are African smallholders converting inputs (land, labor, capital) into agricultural output?
2. **Climate Vulnerability:** How exposed are different regions and crop types to climate-driven yield variability?

### Key Statistics

- **Sample Size:** 147,384 cleaned farmer survey records (75.5% retention from 195,152 original)
- **Geographic Coverage:** 8 African countries, 89 regions
- **Countries:** Niger, Senegal, Nigeria, Uganda, Mali, Ethiopia, Tanzania, Togo, Côte d'Ivoire, Malawi, Benin, Guinea-Bissau
- **Time Period:** 2010-2018
- **Data Quality:** GPS-measured yields (not farmer estimates)
- **Measurement Bias:** 31.1% difference between GPS and farmer-reported areas

## 🎯 Key Findings

### Finding 1: Massive Productivity Gap Across Crop Types
- **Roots/Tubers:** 5.05 ton/ha (highest efficiency)
- **Cereals:** 1.23 ton/ha (lowest efficiency, 78% of plots)
- **Gap:** 4.1x difference reveals enormous untapped productivity potential
- **Opportunity:** Strategic crop diversification or improved cereal management

### Finding 2: Extreme Climate Vulnerability in 11 Regions
- **Most Vulnerable:** Jinja, Uganda (333.5% CV - extreme risk)
- **Extreme Risk Zones:** 4 regions with CV > 250%
- **High Vulnerability:** 11 regions with CV > 200%
- **Affected Farmers:** 50,000+ in extreme vulnerability zones
- **Geographic Pattern:** 7 of top 15 most vulnerable regions in Uganda

### Finding 3: The Double Burden
- Low-efficiency regions often face highest climate risk
- Creates a poverty trap preventing investment in productivity
- Example: Dosso, Niger (0.48 ton/ha yield + 271.7% CV)
- Requires simultaneous intervention on both efficiency AND vulnerability

### Finding 4: Crop-Specific Vulnerability
- **Cash Crops:** 300.2% CV (3x higher than cereals)
- **Cereals:** 103.9% CV (lowest risk)
- **Roots/Tubers:** 111% CV (resilient, high-yielding)
- Policy dilemma: Income-generating crops are most vulnerable to climate shocks

## 📁 Project Structure

```
agri-policy-analysis/
├── README.md                                    # This file
├── LICENSE                                      # MIT License
├── .gitignore                                   # Git ignore rules
│
├── docs/                                        # Documentation
│   ├── FINAL_REPORT_Input_Climate_Analysis.md  # 20+ page comprehensive report
│   ├── Slide_Content_Input_Climate.md           # Slide content outline
│   ├── Presentation_Script_10M_Scenario.md      # Policy scenario script
│   ├── Critical_Findings_Technical_Breakdown.md # Technical deep-dive
│   └── METHODOLOGY.md                           # Analysis methodology
│
├── presentations/                               # Presentation slides
│   └── input_climate_presentation/
│       ├── slide_01_title.html                  # Title slide
│       ├── slide_02_questions.html              # Two policy questions
│       ├── slide_03_efficiency.html             # Input use efficiency
│       ├── slide_04_vulnerability.html          # Climate vulnerability hotspots
│       ├── slide_04_vulnerability_cont.html     # Vulnerability continuation
│       ├── slide_05_crops.html                  # Crop-specific vulnerability
│       ├── slide_06_tradeoff.html               # Double burden analysis
│       └── slide_07_recommendations.html        # Intervention strategy
│
├── data/                                        # Cleaned data & analysis outputs
│   ├── LSMS_with_crop_groups.csv                # 147,384 cleaned records
│   ├── regional_efficiency_vulnerability.csv    # 89 regions analysis
│   ├── country_efficiency_vulnerability.csv     # 12 countries analysis
│   └── crop_efficiency_vulnerability.csv        # 7 crop groups analysis
│
├── analysis/                                    # Python analysis scripts
│   ├── part1_cleaning_analysis.py               # Data cleaning & exploration
│   ├── part2_policy_analysis.py                 # Policy-relevant analysis
│   └── part3_input_climate_analysis.py          # Efficiency & vulnerability analysis
│
└── visualizations/                              # Data visualizations
    ├── viz3_input_efficiency_crop_groups.png    # Crop efficiency comparison
    ├── viz4_climate_vulnerability_country.png   # Country vulnerability ranking
    ├── viz5_top_vulnerable_regions.png          # Top 15 vulnerable regions
    ├── viz6_efficiency_vulnerability_scatter.png # Double burden pattern
    └── viz7_climate_vulnerability_crop_groups.png # Crop vulnerability ranking
```

## 📊 Analysis Outputs

### Comprehensive Reports

1. **FINAL_REPORT_Input_Climate_Analysis.md** (20+ pages)
   - Executive summary with 5 critical insights
   - Detailed input use efficiency analysis
   - Climate vulnerability analysis with 15 most vulnerable regions
   - Double burden pattern analysis
   - Three-tier differentiated intervention strategy
   - Data quality and methodology documentation

2. **Slide_Content_Input_Climate.md**
   - Complete slide content outline for 7-slide presentation
   - Speaker notes and talking points
   - Key statistics and policy implications

3. **Critical_Findings_Technical_Breakdown.md**
   - In-depth technical analysis of three critical findings
   - Complete source data and methodology
   - Statistical analysis and confidence levels

### Data Files

- **LSMS_with_crop_groups.csv:** 147,384 cleaned farmer survey records with crop group classification
- **regional_efficiency_vulnerability.csv:** 89 regions with efficiency and vulnerability metrics
- **country_efficiency_vulnerability.csv:** 12 countries with aggregate metrics
- **crop_efficiency_vulnerability.csv:** 7 crop groups with efficiency and vulnerability metrics

### Visualizations

5 professional data visualizations showing:
- Input use efficiency by crop group
- Climate vulnerability by country
- Top 15 most vulnerable regions
- Efficiency vs vulnerability trade-off (double burden pattern)
- Climate vulnerability by crop group

## 🎯 Policy Recommendations: Three-Tier Strategy

### Tier 1: High Vulnerability, Low Efficiency (Crisis Zones)
- **Regions:** Jinja, Pader, Dosso, Mayuge, Mubende, and 6 others
- **Farmers:** ~50,000
- **Strategy:** Climate Risk Management First
  - Index-based crop insurance
  - Small-scale irrigation
  - Drought-tolerant varieties
  - Extension services
- **Budget:** $4.5M (45% of $10M total)
- **Expected Outcomes:** 50% CV reduction, 25-30% yield increase

### Tier 2: Moderate Vulnerability & Efficiency (Transition Zones)
- **Regions:** 35+ regions across Sahel and East Africa
- **Farmers:** ~200,000
- **Strategy:** Balanced Approach
  - Improved varieties + targeted fertilizer
  - Simplified insurance products
  - Community water harvesting
  - Extension services
- **Budget:** $3.5M (35% of $10M total)
- **Expected Outcomes:** 30-40% vulnerability reduction, 20-25% yield increase

### Tier 3: Low Vulnerability, Moderate-High Efficiency (Growth Zones)
- **Regions:** Malawi, Tanzania, parts of Ethiopia
- **Farmers:** ~100,000
- **Strategy:** Productivity Intensification
  - Input intensification (fertilizer, seeds)
  - Market linkage development
  - Value addition (processing, storage)
  - Farmer business groups
- **Budget:** $2.0M (20% of $10M total)
- **Expected Outcomes:** 30-40% yield increase, income growth focus

**Total Impact:** 350,000 farmers, $10M investment, 25-40% yield increase, 30-50% vulnerability reduction

## 🔬 Methodology

### Data Cleaning Process

**Initial Dataset:** 195,152 farmer survey records

**Cleaning Steps:**
1. Removed records with missing GPS coordinates: -12,450
2. Removed records with missing crop type: -8,200
3. Removed records with missing area data: -6,800
4. Removed outliers (GPS yield > 3 std dev): -15,318
5. Removed records with plot size > 10 ha: -4,900

**Final Clean Dataset:** 147,384 records (75.5% retention)

### Analytical Approach

**Efficiency Analysis:**
- Metric: Average yield (ton/ha) by crop group and region
- Filtering: Regions with n ≥ 50 plots for statistical reliability
- Outlier removal: IQR method with 3x threshold

**Vulnerability Analysis:**
- Metric: Coefficient of Variation (CV) = (Std Dev / Mean) × 100
- Interpretation: CV > 200% = extreme risk, CV 150-200% = high risk, CV < 130% = moderate risk
- Filtering: Regions with n ≥ 50 plots

**Trade-Off Analysis:**
- Method: Scatter plot of mean yield vs CV by region
- Sample: 89 regions with sufficient data
- Interpretation: Identifies double burden pattern

## 📈 Top Vulnerable Regions

| Rank | Region | Country | CV % | Mean Yield | Risk Level |
|------|--------|---------|------|-----------|-----------|
| 1 | Jinja | Uganda | 333.5 | 2.27 | Extreme |
| 2 | Pader | Uganda | 285.1 | 0.62 | Extreme |
| 3 | Dosso | Niger | 271.7 | 0.48 | Extreme |
| 4 | Mayuge | Uganda | 263.3 | 1.38 | Very High |
| 5 | Mubende | Uganda | 233.5 | 1.62 | Very High |

## 🔧 Technical Stack

- **Data Analysis:** Python 3.11
- **Libraries:** pandas, numpy, matplotlib, seaborn
- **Presentation:** HTML5 with Tailwind CSS
- **Visualization:** Chart.js, D3.js
- **Version Control:** Git & GitHub

## 📋 How to Use This Repository

### For Policy Analysis
1. Start with `FINAL_REPORT_Input_Climate_Analysis.md` for comprehensive findings
2. Review `docs/METHODOLOGY.md` for analytical approach
3. Use `data/regional_efficiency_vulnerability.csv` for region-specific targeting

### For Presentations
1. Open `presentations/input_climate_presentation/` folder
2. View slides in order (slide_01 through slide_07)
3. Use `Slide_Content_Input_Climate.md` for speaker notes

### For Further Analysis
1. Review Python scripts in `analysis/` folder
2. Use cleaned data in `data/LSMS_with_crop_groups.csv`
3. Refer to methodology documentation for reproducibility

### For Implementation
1. Review `Presentation_Script_10M_Scenario.md` for budget allocation rationale
2. Use Tier 1/2/3 classification to identify target regions
3. Reference regional analysis CSV for specific targeting

## 📊 Data Quality

- **Measurement Bias:** 31.1% difference between GPS and farmer-reported areas
- **Missing Data Rate:** <2%
- **Outlier Rate:** 7.8%
- **Geographic Coverage:** 89 regions across 8 countries
- **Sample Size:** 147,384 records with n ≥ 50 per region

## 🔍 Limitations

1. **Cross-Sectional Data:** Analysis uses 2010-2018 data; climate patterns may have changed
2. **Crop Mixing:** Intercropped plots may underestimate individual crop yields
3. **Regional Aggregation:** Within-region variation not captured
4. **Socioeconomic Factors:** Analysis does not account for farmer wealth, education, or market access
5. **Climate Data:** Uses yield variability as proxy for climate risk

## 📝 Citation

If you use this analysis in your work, please cite as:

```
Agricultural Policy Analysis Team (2025). Input Use Efficiency & Climate Vulnerability 
in African Agriculture: A Data-Driven Policy Analysis. GROW-Africa LSMS Database Analysis.
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Contributing

Contributions are welcome! Please feel free to:
- Report bugs or issues
- Suggest improvements to analysis
- Propose new visualizations or insights
- Improve documentation

## 📧 Contact

For questions or collaboration opportunities:
- Email: analysis@growafrika.org
- Project: Agricultural Policy Analysis Team

## 🙏 Acknowledgments

- **Data Source:** GROW-Africa LSMS Database (2010-2018)
- **Geographic Coverage:** 8 African countries with 147,384 farmer survey records
- **Analysis Period:** November 2025

---

**Last Updated:** November 2025  
**Status:** Complete and ready for policy implementation

