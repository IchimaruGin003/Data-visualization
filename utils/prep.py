import pandas as pd
import numpy as np

def clean_data(df):
    """
    Clean and preprocess the NHANES dataset
    """
    if df.empty:
        return df
    
    df_clean = df.copy()
    
    # Handle missing values - we'll document what we do
    missing_before = df_clean.isnull().sum().sum()
    
    # For critical demographic columns, we might want to keep but note missing
    # For now, we'll just document the missingness
    
    # Create additional useful features if needed
    if 'bmi' in df_clean.columns:
        df_clean['bmi_category_detailed'] = pd.cut(
            df_clean['bmi'],
            bins=[0, 18.5, 25, 30, 35, 40, 100],
            labels=['Underweight', 'Normal', 'Overweight', 'Obese I', 'Obese II', 'Obese III']
        )
    
    return df_clean

def create_analytical_tables(df):
    """
    Create pre-aggregated tables for different analytical views
    """
    tables = {}
    
    if df.empty:
        return tables
    
    # Demographic summary table
    if all(col in df.columns for col in ['age_group', 'gender', 'bmi']):
        tables['demographic_bmi'] = df.groupby(['age_group', 'gender'])['bmi'].agg(['mean', 'std', 'count']).reset_index()
    
    # Nutrition analysis by BMI category
    if all(col in df.columns for col in ['bmi_category', 'protein_pct', 'carb_pct', 'fat_pct']):
        tables['nutrition_by_bmi'] = df.groupby('bmi_category')[['protein_pct', 'carb_pct', 'fat_pct']].mean().reset_index()
    
    # Activity level analysis
    if 'activity_level' in df.columns and 'bmi' in df.columns:
        tables['activity_bmi'] = df.groupby('activity_level')['bmi'].agg(['mean', 'std', 'count']).reset_index()
    
    return tables