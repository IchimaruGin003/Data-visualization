import streamlit as st
import pandas as pd
import os

def load_data():
    """
    Load the NHANES dataset from the data directory
    """
    try:
        # Try to load from data directory
        file_path = "data/nhanes_complete_dataset_fixed.csv"
        df = pd.read_csv(file_path)
        st.success(f"✅ Dataset loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
        return df
    except FileNotFoundError:
        st.error("❌ Dataset file not found. Please ensure the file is in the data/ directory.")
        # Return empty dataframe with expected structure
        return pd.DataFrame()
    except Exception as e:
        st.error(f"❌ Error loading dataset: {e}")
        return pd.DataFrame()

def get_data_summary(df):
    """
    Generate basic data summary for display
    """
    if df.empty:
        return {}
    
    summary = {
        'total_records': len(df),
        'total_columns': len(df.columns),
        'demographic_columns': ['age', 'gender', 'race', 'education'],
        'nutrition_columns': ['total_calories', 'protein', 'carbs', 'fat', 'sugar', 'fiber'],
        'health_columns': ['bmi', 'waist', 'total_cholesterol', 'hdl_cholesterol', 'hba1c', 'fasting_glucose'],
        'activity_columns': ['sedentary_time', 'activity_level']
    }
    return summary