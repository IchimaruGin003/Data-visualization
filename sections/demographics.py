import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.viz import create_bmi_distribution, create_demographic_analysis

def show_demographics(df):
    st.header("👥 Demographic Analysis")
    
    if df is None or df.empty:
        st.warning("No data available for analysis.")
        return
    
    # Key demographic metrics
    st.subheader("📈 Population Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        avg_age = df['age'].mean()
        st.metric("Average Age", f"{avg_age:.1f} years")
    
    with col2:
        gender_dist = df['gender'].value_counts(normalize=True)
        female_pct = gender_dist.get('Female', 0) * 100
        st.metric("Female Participants", f"{female_pct:.1f}%")
    
    with col3:
        avg_bmi = df['bmi'].mean()
        bmi_category = "Normal" if 18.5 <= avg_bmi < 25 else "Overweight" if 25 <= avg_bmi < 30 else "Obese"
        st.metric("Average BMI", f"{avg_bmi:.1f}", bmi_category)
    
    with col4:
        poverty_avg = df['poverty_ratio'].mean()
        st.metric("Average Poverty Ratio", f"{poverty_avg:.2f}")
    
    st.markdown("---")
    
    # Demographic distributions
    st.subheader("📊 Demographic Distributions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Gender distribution
        if 'gender' in df.columns:
            gender_counts = df['gender'].value_counts()
            fig_gender = px.pie(
                values=gender_counts.values,
                names=gender_counts.index,
                title="Gender Distribution",
                color_discrete_sequence=['#1f77b4', '#ff7f0e']
            )
            st.plotly_chart(fig_gender, use_container_width=True)
    
    with col2:
        # Race/ethnicity distribution
        if 'race' in df.columns:
            race_counts = df['race'].value_counts()
            fig_race = px.pie(
                values=race_counts.values,
                names=race_counts.index,
                title="Race/Ethnicity Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(fig_race, use_container_width=True)
    
    # Age group analysis
    st.subheader("👥 Age Group Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if 'age_group' in df.columns:
            age_group_counts = df['age_group'].value_counts().sort_index()
            fig_age = px.bar(
                x=age_group_counts.index,
                y=age_group_counts.values,
                title="Participants by Age Group",
                labels={'x': 'Age Group', 'y': 'Count'},
                color=age_group_counts.values,
                color_continuous_scale='blues'
            )
            st.plotly_chart(fig_age, use_container_width=True)
    
    with col2:
        if all(col in df.columns for col in ['age_group', 'bmi']):
            age_bmi = df.groupby('age_group')['bmi'].mean().reset_index()
            fig_age_bmi = px.bar(
                age_bmi,
                x='age_group',
                y='bmi',
                title="Average BMI by Age Group",
                labels={'bmi': 'Average BMI', 'age_group': 'Age Group'},
                color='bmi',
                color_continuous_scale='reds'
            )
            # Add reference lines
            fig_age_bmi.add_hline(y=25, line_dash="dash", line_color="green", 
                                annotation_text="Normal Weight")
            fig_age_bmi.add_hline(y=30, line_dash="dash", line_color="orange", 
                                annotation_text="Obese Threshold")
            st.plotly_chart(fig_age_bmi, use_container_width=True)
    
    st.markdown("---")
    
    # BMI analysis by demographics
    st.subheader("⚖️ BMI Analysis by Demographics")
    
    # BMI by gender
    col1, col2 = st.columns(2)
    
    with col1:
        if all(col in df.columns for col in ['gender', 'bmi']):
            fig_bmi_gender = create_bmi_distribution(df, 'gender')
            if fig_bmi_gender:
                st.plotly_chart(fig_bmi_gender, use_container_width=True)
    
    with col2:
        if all(col in df.columns for col in ['race', 'bmi']):
            # Show top 6 races for better visualization
            race_bmi = df.groupby('race')['bmi'].mean().sort_values(ascending=False).head(6)
            fig_race_bmi = px.bar(
                x=race_bmi.index,
                y=race_bmi.values,
                title="Average BMI by Race/Ethnicity (Top 6)",
                labels={'x': 'Race/Ethnicity', 'y': 'Average BMI'},
                color=race_bmi.values,
                color_continuous_scale='viridis'
            )
            fig_race_bmi.add_hline(y=25, line_dash="dash", line_color="green")
            fig_race_bmi.add_hline(y=30, line_dash="dash", line_color="red")
            st.plotly_chart(fig_race_bmi, use_container_width=True)
    
    # Education and BMI
    st.subheader("🎓 Education Level Analysis")
    
    if all(col in df.columns for col in ['education', 'bmi']):
        # Clean education data for better visualization
        education_bmi = df.groupby('education')['bmi'].agg(['mean', 'count']).reset_index()
        education_bmi = education_bmi[education_bmi['count'] > 10]  # Filter small groups
        
        if not education_bmi.empty:
            col1, col2 = st.columns(2)
            
            with col1:
                fig_edu_dist = px.bar(
                    education_bmi,
                    x='education',
                    y='count',
                    title="Participants by Education Level",
                    labels={'count': 'Number of Participants', 'education': 'Education Level'},
                    color='count',
                    color_continuous_scale='greens'
                )
                st.plotly_chart(fig_edu_dist, use_container_width=True)
            
            with col2:
                fig_edu_bmi = px.bar(
                    education_bmi,
                    x='education',
                    y='mean',
                    title="Average BMI by Education Level",
                    labels={'mean': 'Average BMI', 'education': 'Education Level'},
                    color='mean',
                    color_continuous_scale='oranges'
                )
                fig_edu_bmi.add_hline(y=25, line_dash="dash", line_color="green")
                fig_edu_bmi.add_hline(y=30, line_dash="dash", line_color="red")
                st.plotly_chart(fig_edu_bmi, use_container_width=True)
            
            # Insight based on data
            st.info("""
            **Initial Observation**: Through analyzing the charts above, we can observe patterns between education levels and BMI. 
            The data suggests that highere ducation levels may be associated with lower BMI values, 
            though further statistical analysis would be needed to confirm significance.
            """)