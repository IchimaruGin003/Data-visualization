import streamlit as st
import pandas as pd

def show_intro(df):
    st.header("📊 Introduction & Overview")
    
    # 项目背景 - 数据分析核心
    st.subheader("Project Context")
    st.markdown("""
    This dashboard explores the relationship between **nutrition, physical activity, and obesity** 
    using the NHANES (National Health and Nutrition Examination Survey) dataset. 
    
    The analysis aims to:
    - 🔍 Understand demographic patterns in obesity and nutrition
    - 📈 Analyze the impact of dietary habits on BMI and health markers  
    - 🏃 Examine physical activity levels across different groups
    - 🎯 Identify key health indicators and risk factors
    - 🔬 Apply data-driven approaches to understand metabolic health
    """)
    
    # 个人动机 - 使用你喜欢的那个版本
    with st.expander("🎯 Personal Motivation & Scientific Journey", expanded=False):
        st.markdown("""
        ### My Exploration into Nutritional & Exercise Informatics
        
        *"Having experienced the challenges of weight management firsthand - from successfully losing 13kg 
        to unfortunately regaining even more - I became deeply fascinated by the actual mechanisms behind 
        these metabolic processes.*
        
        **What Truly Captures My Curiosity:**
        
        - **The Hormonal Orchestra**: I'm endlessly curious about how insulin, cortisol, and other 
          hormones create complex feedback loops that influence everything from fat storage to 
          energy utilization
          
        - **The Exercise Efficiency Puzzle**: Why does excessive cardio sometimes hinder rather than help 
          fat loss? What's the real relationship between different exercise modalities and 
          metabolic adaptation?
          
        - **Metabolic Marvels**: The process of gluconeogenesis - how our bodies can create 
          glucose from non-carbohydrate sources - represents the kind of biological complexity 
          that I find fascinating
          
        - **Food as Biological Information**: How do different food qualities, artificial sweeteners, and 
          nutrient timing act as signals that influence our physiology in profound ways?
        
        *This project represents my first systematic step in applying informatics methodologies 
        to nutritional and exercise science. It's where personal experience meets scientific 
        curiosity, and where data analysis becomes a tool for unraveling complex biological systems.*
        
        **My Research Direction**: I'm developing my focus on **nutritional and exercise informatics** - 
        applying computational and data science methods to understand the complex interactions 
        between diet, activity, and metabolic health.
        """)
    
    st.markdown("---")
    
    # 数据集概述 - 数据分析内容
    st.subheader("📋 Dataset Overview")
    
    if df is not None and not df.empty:
        # 基本统计信息
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Age Range", 
                     f"{df['age'].min():.0f}-{df['age'].max():.0f}",
                     "years")
        
        with col2:
            gender_dist = df['gender'].value_counts()
            st.metric("Gender Distribution", 
                     f"{gender_dist.get('Female', 0):,} F, {gender_dist.get('Male', 0):,} M")
        
        with col3:
            st.metric("Average Waist Circumference", 
                     f"{df['waist'].mean():.1f} cm")
        
        with col4:
            st.metric("Sedentary Time", 
                     f"{df['sedentary_time'].mean():.1f} min/day")
        
        # 数据质量部分
        st.subheader("📁 Data Structure")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Key Variables Available:**")
            st.markdown("""
            - **Demographics**: age, gender, race, education
            - **Anthropometrics**: weight, height, BMI, waist circumference
            - **Nutrition**: total calories, protein, carbs, fat, sugar, fiber
            - **Health Metrics**: cholesterol, HbA1c, fasting glucose
            - **Activity**: sedentary time, activity level
            """)
        
        with col2:
            st.write("**Data Quality Snapshot:**")
            missing_data = df.isnull().sum()
            total_cells = df.size
            missing_percentage = (missing_data.sum() / total_cells) * 100
            
            st.metric("Missing Values", f"{missing_data.sum():,}", f"{missing_percentage:.1f}%")
            st.metric("Complete Cases", f"{df.dropna().shape[0]:,}")
    
    else:
        st.warning("No data available. Please check the data file path.")
    
    st.markdown("---")
    
    # 研究问题
    st.subheader("🎯 Key Research Questions")
    
    st.markdown("""
    Through this analysis, we aim to answer:
    
    1. **Demographic Patterns**: How do obesity rates vary across different demographic groups?
    2. **Nutrition Impact**: What is the relationship between macronutrient distribution and BMI?
    3. **Activity Levels**: How does sedentary time correlate with obesity metrics?
    4. **Health Indicators**: What are the relationships between BMI and key health markers?
    5. **Behavioral Intent**: How does weight change intent relate to current weight status?
    """)
    
    # 数据源和限制
    st.subheader("📝 Data Source & Limitations")
    
    st.info("""
    **Data Source**: NHANES (National Health and Nutrition Examination Survey)  
    **Sample**: Nationally representative sample of the US population  
    
    **Limitations to Consider**:
    - Self-reported data for some variables
    - Cross-sectional design limits causal inferences
    - Missing data in some measurements
    - Regional focus on US population
    """)