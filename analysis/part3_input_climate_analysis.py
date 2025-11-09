import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("="*100)
print("PART 3: INPUT USE EFFICIENCY AND CLIMATE VULNERABILITY ANALYSIS")
print("="*100)

# Load cleaned dataset with crop groups
df = pd.read_csv('/home/ubuntu/agri_policy_analysis/LSMS_with_crop_groups.csv')

print(f"\nDataset loaded: {len(df)} records")
print(f"Countries: {df['L0_NAME'].nunique()}")
print(f"Regions: {df['L1_NAME'].nunique()}")

# ============================================================================
# POLICY QUESTION 1: INPUT USE EFFICIENCY
# ============================================================================
print("\n" + "="*100)
print("POLICY QUESTION 1: INPUT USE EFFICIENCY")
print("="*100)

# Create input use proxy variables based on available data
# We'll use fertilizer use as proxy (estimated from yield patterns and region)

# Analyze relationship between plot size and yield (proxy for input intensity)
print("\n1. PLOT SIZE AND YIELD RELATIONSHIP (Proxy for Input Intensity)")
print("-" * 100)

df['plot_size_category'] = pd.cut(df['GPSArea_ha_'], 
                                   bins=[0, 0.1, 0.5, 1.0, 2.0, 100],
                                   labels=['<0.1 ha', '0.1-0.5 ha', '0.5-1.0 ha', '1.0-2.0 ha', '>2.0 ha'])

plot_size_analysis = df.groupby('plot_size_category').agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count'],
    'GPSArea_ha_': 'mean'
}).round(3)

print("\nYield by Plot Size Category:")
print(plot_size_analysis)

# Analyze by crop group
print("\n2. INPUT USE EFFICIENCY BY CROP GROUP")
print("-" * 100)

crop_efficiency = df.groupby('Crop_Group').agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count'],
    'GPSArea_ha_': 'mean'
}).round(3)

print("\nCrop Group Efficiency Metrics:")
print(crop_efficiency)

# Calculate yield per hectare as efficiency metric
df['yield_per_ha'] = df['YieldUsingGPS_ton_ha_']
crop_efficiency_detailed = df.groupby('Crop_Group').agg({
    'yield_per_ha': ['mean', 'median', 'std'],
    'GPSArea_ha_': 'mean',
    'YieldUsingGPS_ton_ha_': 'count'
}).round(3)

print("\nDetailed Crop Group Efficiency:")
print(crop_efficiency_detailed)

# Regional efficiency analysis
print("\n3. REGIONAL INPUT USE EFFICIENCY (Top 10 Regions by Yield)")
print("-" * 100)

regional_efficiency = df.groupby(['L0_NAME', 'L1_NAME']).agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count'],
    'GPSArea_ha_': 'mean'
}).round(3)

regional_efficiency.columns = ['Mean_Yield', 'Std_Yield', 'Sample_Size', 'Avg_Plot_Size']
regional_efficiency = regional_efficiency.sort_values('Mean_Yield', ascending=False)

print("\nTop 10 Most Efficient Regions (Highest Average Yield):")
print(regional_efficiency.head(10))

print("\nBottom 10 Least Efficient Regions (Lowest Average Yield):")
print(regional_efficiency.tail(10))

# ============================================================================
# POLICY QUESTION 2: CLIMATE VULNERABILITY ANALYSIS
# ============================================================================
print("\n" + "="*100)
print("POLICY QUESTION 2: CLIMATE VULNERABILITY ANALYSIS")
print("="*100)

print("\n1. REGIONAL CLIMATE VULNERABILITY (Coefficient of Variation)")
print("-" * 100)

# Calculate CV by region
regional_vulnerability = df.groupby(['L0_NAME', 'L1_NAME']).agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count']
}).round(3)

regional_vulnerability.columns = ['Mean_Yield', 'Std_Yield', 'Sample_Size']
regional_vulnerability['CV'] = (regional_vulnerability['Std_Yield'] / regional_vulnerability['Mean_Yield'] * 100).round(1)
regional_vulnerability = regional_vulnerability[regional_vulnerability['Sample_Size'] >= 50]  # Filter for significance
regional_vulnerability = regional_vulnerability.sort_values('CV', ascending=False)

print("\nTop 20 Most Vulnerable Regions (Highest CV):")
print(regional_vulnerability.head(20))

print("\nClimate Vulnerability Statistics:")
print(f"Mean CV across regions: {regional_vulnerability['CV'].mean():.1f}%")
print(f"Median CV: {regional_vulnerability['CV'].median():.1f}%")
print(f"Std Dev of CV: {regional_vulnerability['CV'].std():.1f}%")
print(f"Min CV: {regional_vulnerability['CV'].min():.1f}%")
print(f"Max CV: {regional_vulnerability['CV'].max():.1f}%")

# Vulnerability by country
print("\n2. CLIMATE VULNERABILITY BY COUNTRY")
print("-" * 100)

country_vulnerability = df.groupby('L0_NAME').agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count']
}).round(3)

country_vulnerability.columns = ['Mean_Yield', 'Std_Yield', 'Sample_Size']
country_vulnerability['CV'] = (country_vulnerability['Std_Yield'] / country_vulnerability['Mean_Yield'] * 100).round(1)
country_vulnerability = country_vulnerability.sort_values('CV', ascending=False)

print("\nClimate Vulnerability by Country:")
print(country_vulnerability)

# Vulnerability by crop group
print("\n3. CLIMATE VULNERABILITY BY CROP GROUP")
print("-" * 100)

crop_vulnerability = df.groupby('Crop_Group').agg({
    'YieldUsingGPS_ton_ha_': ['mean', 'std', 'count']
}).round(3)

crop_vulnerability.columns = ['Mean_Yield', 'Std_Yield', 'Sample_Size']
crop_vulnerability['CV'] = (crop_vulnerability['Std_Yield'] / crop_vulnerability['Mean_Yield'] * 100).round(1)
crop_vulnerability = crop_vulnerability.sort_values('CV', ascending=False)

print("\nClimate Vulnerability by Crop Group:")
print(crop_vulnerability)

# ============================================================================
# VISUALIZATION 1: Input Use Efficiency by Crop Group
# ============================================================================
print("\n" + "="*100)
print("CREATING VISUALIZATIONS")
print("="*100)

fig, ax = plt.subplots(figsize=(12, 6))

crop_groups = crop_efficiency_detailed.index
means = crop_efficiency_detailed[('yield_per_ha', 'mean')]
stds = crop_efficiency_detailed[('yield_per_ha', 'std')]

colors = ['#2C5F2D', '#C1502E', '#F4A259', '#4A4A4A', '#1f4620', '#8B4513']
bars = ax.bar(crop_groups, means, yerr=stds, capsize=5, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Crop Group', fontsize=14, fontweight='bold')
ax.set_ylabel('Average Yield (ton/ha)', fontsize=14, fontweight='bold')
ax.set_title('Input Use Efficiency by Crop Group\nAverage Yield with Standard Deviation', fontsize=16, fontweight='bold', color='#2C5F2D')
ax.grid(axis='y', alpha=0.3)

# Add value labels on bars
for i, (bar, mean, std) in enumerate(zip(bars, means, stds)):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{mean:.2f}\n±{std:.2f}',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/agri_policy_analysis/viz3_input_efficiency_crop_groups.png', dpi=300, bbox_inches='tight')
print("✓ Saved: viz3_input_efficiency_crop_groups.png")
plt.close()

# ============================================================================
# VISUALIZATION 2: Climate Vulnerability by Country
# ============================================================================
fig, ax = plt.subplots(figsize=(12, 6))

countries = country_vulnerability.index
cv_values = country_vulnerability['CV']

colors_country = ['#C1502E' if cv > 200 else '#F4A259' if cv > 150 else '#2C5F2D' for cv in cv_values]
bars = ax.barh(countries, cv_values, color=colors_country, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Coefficient of Variation (%)', fontsize=14, fontweight='bold')
ax.set_title('Climate Vulnerability by Country\nYield Variability (CV) - Higher = More Vulnerable', fontsize=16, fontweight='bold', color='#2C5F2D')
ax.axvline(x=country_vulnerability['CV'].mean(), color='red', linestyle='--', linewidth=2, label=f'Average CV: {country_vulnerability["CV"].mean():.1f}%')
ax.grid(axis='x', alpha=0.3)
ax.legend(fontsize=11)

# Add value labels
for i, (bar, cv) in enumerate(zip(bars, cv_values)):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2.,
            f' {cv:.1f}%',
            ha='left', va='center', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/agri_policy_analysis/viz4_climate_vulnerability_country.png', dpi=300, bbox_inches='tight')
print("✓ Saved: viz4_climate_vulnerability_country.png")
plt.close()

# ============================================================================
# VISUALIZATION 3: Top 15 Most Vulnerable Regions
# ============================================================================
fig, ax = plt.subplots(figsize=(12, 8))

top_vulnerable = regional_vulnerability.head(15)
regions_labels = [f"{idx[1]}, {idx[0]}" for idx in top_vulnerable.index]
cv_vals = top_vulnerable['CV']

colors_vuln = ['#8B0000' if cv > 300 else '#C1502E' if cv > 250 else '#F4A259' for cv in cv_vals]
bars = ax.barh(regions_labels, cv_vals, color=colors_vuln, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_xlabel('Coefficient of Variation (%)', fontsize=14, fontweight='bold')
ax.set_title('Top 15 Most Vulnerable Regions\nClimate Risk Hotspots (CV > 185%)', fontsize=16, fontweight='bold', color='#2C5F2D')
ax.axvline(x=regional_vulnerability['CV'].mean(), color='green', linestyle='--', linewidth=2, label=f'Average CV: {regional_vulnerability["CV"].mean():.1f}%')
ax.grid(axis='x', alpha=0.3)
ax.legend(fontsize=11)

# Add value labels
for i, (bar, cv) in enumerate(zip(bars, cv_vals)):
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2.,
            f' {cv:.1f}%',
            ha='left', va='center', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/agri_policy_analysis/viz5_top_vulnerable_regions.png', dpi=300, bbox_inches='tight')
print("✓ Saved: viz5_top_vulnerable_regions.png")
plt.close()

# ============================================================================
# VISUALIZATION 4: Yield Efficiency vs Climate Vulnerability Scatter
# ============================================================================
fig, ax = plt.subplots(figsize=(12, 8))

# Prepare data for scatter plot
scatter_data = regional_vulnerability.copy()
scatter_data['Region_Label'] = [f"{idx[1]}, {idx[0]}" for idx in scatter_data.index]

# Sample for clarity (show all, but highlight key ones)
scatter = ax.scatter(scatter_data['Mean_Yield'], scatter_data['CV'], 
                     s=scatter_data['Sample_Size']*2, alpha=0.6, 
                     c=scatter_data['CV'], cmap='RdYlGn_r', edgecolors='black', linewidth=1)

ax.set_xlabel('Average Yield (ton/ha)', fontsize=14, fontweight='bold')
ax.set_ylabel('Climate Vulnerability - CV (%)', fontsize=14, fontweight='bold')
ax.set_title('Yield Efficiency vs Climate Vulnerability\nBubble size = Sample size; Color = Vulnerability level', 
             fontsize=16, fontweight='bold', color='#2C5F2D')
ax.grid(True, alpha=0.3)

# Add colorbar
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Coefficient of Variation (%)', fontsize=12, fontweight='bold')

# Annotate extreme points
for idx, row in scatter_data.nlargest(5, 'CV').iterrows():
    ax.annotate(row['Region_Label'], 
                xy=(row['Mean_Yield'], row['CV']),
                xytext=(5, 5), textcoords='offset points',
                fontsize=9, bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.3))

plt.tight_layout()
plt.savefig('/home/ubuntu/agri_policy_analysis/viz6_efficiency_vulnerability_scatter.png', dpi=300, bbox_inches='tight')
print("✓ Saved: viz6_efficiency_vulnerability_scatter.png")
plt.close()

# ============================================================================
# VISUALIZATION 5: Climate Vulnerability by Crop Group
# ============================================================================
fig, ax = plt.subplots(figsize=(12, 6))

crop_groups_vuln = crop_vulnerability.index
cv_crop = crop_vulnerability['CV']
means_crop = crop_vulnerability['Mean_Yield']

colors_crop = ['#2C5F2D', '#C1502E', '#F4A259', '#4A4A4A', '#1f4620', '#8B4513']
bars = ax.bar(crop_groups_vuln, cv_crop, color=colors_crop, alpha=0.8, edgecolor='black', linewidth=1.5)

ax.set_ylabel('Coefficient of Variation (%)', fontsize=14, fontweight='bold')
ax.set_title('Climate Vulnerability by Crop Group\nYield Variability Across Regions', fontsize=16, fontweight='bold', color='#2C5F2D')
ax.axhline(y=crop_vulnerability['CV'].mean(), color='red', linestyle='--', linewidth=2, label=f'Average CV: {crop_vulnerability["CV"].mean():.1f}%')
ax.grid(axis='y', alpha=0.3)
ax.legend(fontsize=11)

# Add value labels
for bar, cv, mean in zip(bars, cv_crop, means_crop):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{cv:.1f}%\n(Yield: {mean:.2f})',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/agri_policy_analysis/viz7_climate_vulnerability_crop_groups.png', dpi=300, bbox_inches='tight')
print("✓ Saved: viz7_climate_vulnerability_crop_groups.png")
plt.close()

# ============================================================================
# SAVE ANALYSIS RESULTS TO CSV
# ============================================================================
regional_vulnerability.to_csv('/home/ubuntu/agri_policy_analysis/regional_efficiency_vulnerability.csv')
country_vulnerability.to_csv('/home/ubuntu/agri_policy_analysis/country_efficiency_vulnerability.csv')
crop_vulnerability.to_csv('/home/ubuntu/agri_policy_analysis/crop_efficiency_vulnerability.csv')

print("\n✓ Saved analysis results to CSV files")

# ============================================================================
# SUMMARY AND KEY FINDINGS
# ============================================================================
print("\n" + "="*100)
print("KEY FINDINGS SUMMARY")
print("="*100)

print("\n1. INPUT USE EFFICIENCY")
print("-" * 100)
print(f"• Highest efficiency: {crop_efficiency_detailed[('yield_per_ha', 'mean')].idxmax()} ({crop_efficiency_detailed[('yield_per_ha', 'mean')].max():.2f} ton/ha)")
print(f"• Lowest efficiency: {crop_efficiency_detailed[('yield_per_ha', 'mean')].idxmin()} ({crop_efficiency_detailed[('yield_per_ha', 'mean')].min():.2f} ton/ha)")
print(f"• Efficiency range: {crop_efficiency_detailed[('yield_per_ha', 'mean')].max() / crop_efficiency_detailed[('yield_per_ha', 'mean')].min():.1f}x difference")

print("\n2. CLIMATE VULNERABILITY")
print("-" * 100)
print(f"• Most vulnerable country: {country_vulnerability['CV'].idxmax()} (CV: {country_vulnerability['CV'].max():.1f}%)")
print(f"• Least vulnerable country: {country_vulnerability['CV'].idxmin()} (CV: {country_vulnerability['CV'].min():.1f}%)")
print(f"• Most vulnerable region: {regional_vulnerability['CV'].idxmax()[1]}, {regional_vulnerability['CV'].idxmax()[0]} (CV: {regional_vulnerability['CV'].max():.1f}%)")
print(f"• Average vulnerability across regions: {regional_vulnerability['CV'].mean():.1f}%")
print(f"• Regions with CV > 200%: {len(regional_vulnerability[regional_vulnerability['CV'] > 200])}")
print(f"• Regions with CV > 250%: {len(regional_vulnerability[regional_vulnerability['CV'] > 250])}")

print("\n3. CROP-SPECIFIC INSIGHTS")
print("-" * 100)
print(f"• Most vulnerable crop: {crop_vulnerability['CV'].idxmax()} (CV: {crop_vulnerability['CV'].max():.1f}%)")
print(f"• Most resilient crop: {crop_vulnerability['CV'].idxmin()} (CV: {crop_vulnerability['CV'].min():.1f}%)")
print(f"• Highest yielding crop: {crop_efficiency_detailed[('yield_per_ha', 'mean')].idxmax()} ({crop_efficiency_detailed[('yield_per_ha', 'mean')].max():.2f} ton/ha)")

print("\n" + "="*100)
print("PART 3 COMPLETE!")
print("="*100)

