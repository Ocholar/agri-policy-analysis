import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Load the data files
print("Loading GROW-Africa datasets...")
print("=" * 80)

# Load LSMS survey data
lsms_survey = pd.read_excel('/home/ubuntu/agri_policy_analysis/GROW-Africa-Database/GROW-Africa_LSMS_survey.xlsx')
print(f"\n1. LSMS Survey Data Shape: {lsms_survey.shape}")
print(f"   Columns: {list(lsms_survey.columns)}")
print(f"   First few rows:")
print(lsms_survey.head(3))

# Load LSMS cropcut data
lsms_cropcut = pd.read_excel('/home/ubuntu/agri_policy_analysis/GROW-Africa-Database/GROW-Africa_LSMS_cropcut.xlsx')
print(f"\n2. LSMS Cropcut Data Shape: {lsms_cropcut.shape}")
print(f"   Columns: {list(lsms_cropcut.columns)}")

# Load Point data
point_data = pd.read_excel('/home/ubuntu/agri_policy_analysis/GROW-Africa-Database/GROW-Africa_Point.xlsx')
print(f"\n3. Point Data Shape: {point_data.shape}")
print(f"   Columns: {list(point_data.columns)}")

# Load Regional data
regional_data = pd.read_excel('/home/ubuntu/agri_policy_analysis/GROW-Africa-Database/GROW-Africa_Regional.xlsx')
print(f"\n4. Regional Data Shape: {regional_data.shape}")
print(f"   Columns: {list(regional_data.columns)}")

# Load spatial lookup tables
l0_lut = pd.read_csv('/home/ubuntu/agri_policy_analysis/Spatial-Look-Up-Tables/Africa_L0_LUT.csv')
l1_lut = pd.read_csv('/home/ubuntu/agri_policy_analysis/Spatial-Look-Up-Tables/Africa_L1_LUT.csv')
l2_lut = pd.read_csv('/home/ubuntu/agri_policy_analysis/Spatial-Look-Up-Tables/Africa_L2_LUT.csv')

print(f"\n5. Spatial Lookup Tables:")
print(f"   L0 (Country) Shape: {l0_lut.shape}")
print(f"   L1 (Region) Shape: {l1_lut.shape}")
print(f"   L2 (Sub-region) Shape: {l2_lut.shape}")

print("\n" + "=" * 80)
print("Data exploration complete!")
