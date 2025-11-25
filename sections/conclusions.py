import streamlit as st
import pandas as pd
import numpy as np

def show_conclusions(raw_df, filtered_df):
    st.header("🔍 Data Quality & Conclusions")
    
    if raw_df is None or raw_df.empty:
        st.warning("No data available for analysis.")
        return
    
    # 数据质量评估
    st.subheader("📋 Data Quality Assessment")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        total_records = len(raw_df)
        st.metric("Total Records", f"{total_records:,}")
    
    with col2:
        total_columns = len(raw_df.columns)
        st.metric("Total Variables", total_columns)
    
    with col3:
        missing_total = raw_df.isnull().sum().sum()
        missing_percentage = (missing_total / (total_records * total_columns)) * 100
        st.metric("Total Missing Values", f"{missing_total:,}", f"{missing_percentage:.1f}%")
    
    st.markdown("---")
    
    # 关键洞察总结 - 基于真实计算
    st.subheader("💡 Key Insights Summary")
    
    # 基于真实数据计算的主要发现
    insights = []
    
    if 'bmi' in raw_df.columns:
        avg_bmi = raw_df['bmi'].mean()
        obesity_rate = (raw_df['bmi'] >= 30).mean() * 100
        insights.append(f"• **Average BMI**: {avg_bmi:.1f} with {obesity_rate:.1f}% of participants classified as obese")
    
    if all(col in raw_df.columns for col in ['bmi', 'gender']):
        bmi_by_gender = raw_df.groupby('gender')['bmi'].mean()
        if len(bmi_by_gender) == 2:
            gender_diff = bmi_by_gender['Male'] - bmi_by_gender['Female']
            insights.append(f"• **BMI difference between genders**: {gender_diff:.2f} points")
    
    if all(col in raw_df.columns for col in ['sedentary_time', 'bmi']):
        sedentary_corr = raw_df['sedentary_time'].corr(raw_df['bmi'])
        insights.append(f"• **Sedentary time and BMI correlation**: {sedentary_corr:.3f}")
    
    if all(col in raw_df.columns for col in ['protein_pct', 'carb_pct', 'fat_pct']):
        avg_protein = raw_df['protein_pct'].mean()
        avg_carbs = raw_df['carb_pct'].mean()
        avg_fat = raw_df['fat_pct'].mean()
        insights.append(f"• **Average macronutrient distribution**: Protein {avg_protein:.1f}%, Carbs {avg_carbs:.1f}%, Fat {avg_fat:.1f}%")
    
    if 'hba1c' in raw_df.columns:
        diabetic_rate = (raw_df['hba1c'] >= 6.5).mean() * 100
        insights.append(f"• **Diabetes prevalence (HbA1c ≥ 6.5%)**: {diabetic_rate:.1f}%")
    
    # 显示洞察
    st.write("**Main Findings from the Analysis:**")
    for insight in insights:
        st.write(insight)
    
    # 个人反思 - 使用你喜欢的版本
    with st.expander("🔬 Personal Reflection & Future Directions", expanded=False):
        st.markdown("""
         ### Building Bridges Between Data and Practice
    
    This project has solidified my interest in developing **nutritional and exercise informatics** 
    as a distinct field that applies computational methods to understand metabolic health.
    
    **Emerging Research Areas I'm Exploring:**
    
    - **Hormonal Data Integration**: How can we better track and analyze the effects of 
      insulin, cortisol, and other hormones on weight regulation?
    
    - **Exercise Optimization**: Using data to understand why different exercise modalities 
      produce varying results for fat loss and metabolic health
    
    - **Nutrient Timing & Composition**: Analyzing how meal timing, macronutrient distribution, 
      and food quality interact with our circadian biology
    
    - **Personalized Recommendations**: Moving beyond one-size-fits-all advice to 
      data-driven, individualized approaches
    
    **Connecting the Dots**: 
    While my focus is specifically on nutritional and exercise informatics, I'm inspired by 
    how bioinformatics approaches complex biological systems. Both fields share a common 
    foundation in using computational methods to unravel intricate, multi-factor problems 
    in health and biology.
    
    This project represents my first step in building the analytical skills needed to 
    contribute to this emerging field at the intersection of data science, nutrition, 
    and exercise physiology.
        """)
    
    st.markdown("---")
    
    # 数据限制
    st.subheader("⚠️ Data Limitations & Considerations")
    
    st.warning("""
    **Important Limitations to Consider:**
    
    1. **Self-Reported Data**: Some variables rely on self-reporting, which can be subject to bias.
    2. **Cross-Sectional Design**: The data represents a single point in time, limiting causal inferences.
    3. **Missing Data**: Several variables have missing values that could introduce selection bias.
    4. **US Population Focus**: Results may not be generalizable to other populations.
    """)
    
    st.markdown("---")
    
    # 影响和建议
    st.subheader("🎯 Implications & Recommendations")
    
    st.success("""
    **Public Health Implications:**
    
    1. **Targeted Interventions**: Variations in obesity rates across demographic groups suggest the need for tailored approaches.
    2. **Nutrition Education**: Macronutrient patterns highlight opportunities for improved dietary guidance.
    3. **Physical Activity Promotion**: Relationships between sedentary behavior and health outcomes underscore active lifestyle importance.
    4. **Early Screening**: Correlations between BMI and metabolic markers support continued screening for at-risk populations.
    
    **Future Research Directions:**
    • Longitudinal studies to establish causal relationships
    • Intervention studies testing specific dietary and activity approaches
    • Exploration of socioeconomic and environmental determinants
    """)
    
    # 最终行动号召
    st.markdown("---")
    st.subheader("🚀 Next Steps")
    
    st.write("""
    This analysis provides a foundation for understanding nutrition, physical activity, and obesity relationships. 
    
    To build on this work:
    1. **Explore the interactive filters** to examine specific population subgroups
    2. **Download the processed data** for further statistical analysis
    3. **Share insights** with public health professionals
    
    *Thank you for exploring this data story!*
    """)
    
    # 添加下载选项
    if filtered_df is not None and not filtered_df.empty:
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv,
            file_name="nhanes_filtered_analysis.csv",
            mime="text/csv"
        )