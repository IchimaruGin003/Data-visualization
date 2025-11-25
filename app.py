import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns
from utils.io import load_data
from utils.prep import clean_data, create_analytical_tables
from utils.viz import create_bmi_distribution, create_nutrient_analysis, create_demographic_analysis

# Page configuration
st.set_page_config(
    page_title="Nutrition & Obesity Analysis Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data with caching
@st.cache_data(show_spinner="Loading dataset...")
def get_data():
    df = load_data()
    df_clean = clean_data(df)
    tables = create_analytical_tables(df_clean)
    return df_clean, tables

# Load data
try:
    df, tables = get_data()
    data_loaded = True
except Exception as e:
    st.error(f"Error loading data: {e}")
    data_loaded = False

# Add logos in the top right(fixed 6)
# 简单的标题和logo布局
col1, col2, col3 = st.columns([3, 1, 1])
with col1:
    st.title("Nutrition, Physical Activity & Obesity Analysis")
    st.caption("NHANES Dataset Visualization | EFREI Paris & WUT Data Visualization Project")
    st.caption("**Chengyin Zhao** - chengyin.zhao@efrei.net")

with col2:
    try:
        st.image("assets/EFREI-Logo.png", width=120)
    except Exception as e:
        st.error(f"EFREI Logo not found: {e}")

with col3:
    try:
        st.image("assets/WUT-Logo.png", width=120)
    except Exception as e:
        st.error(f"WUT Logo not found: {e}")

st.markdown("---")

# Sidebar for filters
with st.sidebar:
    st.sidebar.markdown("**Course: Data Visualization 2025**")
    st.sidebar.markdown("**Prof. Mano Mathew**")
    st.sidebar.markdown("[Check out this LinkedIn](https://www.linkedin.com/in/manomathew/)", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### Project Student Info")
    st.markdown("**Chengyin Zhao**")
    st.markdown("chengyin.zhao@efrei.net")

    st.header("🔍 Data Filters")
    
    if data_loaded:
        # Demographic filters
        st.subheader("Demographic Filters")
        selected_genders = st.multiselect(
            "Gender",
            options=df['gender'].unique(),
            default=df['gender'].unique()
        )
        
        selected_races = st.multiselect(
            "Race/Ethnicity",
            options=df['race'].unique(),
            default=df['race'].unique()
        )
        
        selected_age_groups = st.multiselect(
            "Age Group",
            options=df['age_group'].unique(),
            default=df['age_group'].unique()
        )
        
        # BMI filter
        st.subheader("Health Filters")
        bmi_range = st.slider(
            "BMI Range",
            min_value=float(df['bmi'].min()),
            max_value=float(df['bmi'].max()),
            value=(float(df['bmi'].min()), float(df['bmi'].max()))
        )
        
        # Activity level filter
        activity_levels = st.multiselect(
            "Activity Level",
            options=df['activity_level'].unique() if 'activity_level' in df.columns else [],
            default=df['activity_level'].unique() if 'activity_level' in df.columns else []
        )
    
    
 

# Main app navigation
st.sidebar.markdown("---")
st.sidebar.markdown("### Navigation")
page = st.sidebar.radio("Go to", [
    "📊 Introduction & Overview",
    "👥 Demographic Analysis", 
    "🍎 Nutrition & BMI Analysis",
    "🏃 Physical Activity Insights",
    "📈 Health Indicators",
    "🔍 Data Quality & Conclusions"
])

# Filter data based on sidebar selections
if data_loaded:
    filtered_df = df[
        (df['gender'].isin(selected_genders)) &
        (df['race'].isin(selected_races)) &
        (df['age_group'].isin(selected_age_groups)) &
        (df['bmi'].between(bmi_range[0], bmi_range[1]))
    ]
    
    if 'activity_level' in df.columns and activity_levels:
        filtered_df = filtered_df[filtered_df['activity_level'].isin(activity_levels)]
else:
    filtered_df = pd.DataFrame()

# Page routing
if page == "📊 Introduction & Overview":
    from sections.intro import show_intro
    show_intro(filtered_df if data_loaded else None)

elif page == "👥 Demographic Analysis":
    from sections.demographics import show_demographics
    show_demographics(filtered_df if data_loaded else None)

elif page == "🍎 Nutrition & BMI Analysis":
    from sections.nutrition import show_nutrition
    show_nutrition(filtered_df if data_loaded else None)

elif page == "🏃 Physical Activity Insights":
    from sections.activity import show_activity
    show_activity(filtered_df if data_loaded else None)

elif page == "📈 Health Indicators":
    from sections.health import show_health
    show_health(filtered_df if data_loaded else None)

elif page == "🔍 Data Quality & Conclusions":
    from sections.conclusions import show_conclusions
    show_conclusions(df if data_loaded else None, filtered_df if data_loaded else None)