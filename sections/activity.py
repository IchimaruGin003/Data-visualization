import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def show_activity(df):
    st.header("🏃 Physical Activity Insights")
    
    if df is None or df.empty:
        st.warning("No data available for analysis.")
        return
    
    # Activity metrics overview
    st.subheader("📊 Activity Level Overview")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if 'sedentary_time' in df.columns:
            avg_sedentary = df['sedentary_time'].mean()
            st.metric("Average Sedentary Time", f"{avg_sedentary:.1f} min/day")
    
    with col2:
        if 'activity_level' in df.columns:
            activity_counts = df['activity_level'].value_counts()
            most_common_activity = activity_counts.index[0] if len(activity_counts) > 0 else "N/A"
            st.metric("Most Common Activity Level", most_common_activity)
    
    with col3:
        if all(col in df.columns for col in ['sedentary_time', 'bmi']):
            correlation = df['sedentary_time'].corr(df['bmi'])
            st.metric("Sedentary-BMI Correlation", f"{correlation:.3f}")
    
    st.markdown("---")
    
    # Activity level analysis
    st.subheader("🎯 Activity Level Distribution")
    
    if 'activity_level' in df.columns:
        col1, col2 = st.columns(2)
        
        with col1:
            activity_dist = df['activity_level'].value_counts()
            fig_activity_pie = px.pie(
                values=activity_dist.values,
                names=activity_dist.index,
                title="Activity Level Distribution",
                color_discrete_sequence=px.colors.qualitative.Pastel
            )
            st.plotly_chart(fig_activity_pie, use_container_width=True)
        
        with col2:
            # Activity level by demographic
            demographic_var = st.selectbox(
                "View activity levels by:",
                ['gender', 'age_group', 'race'],
                key='activity_demographic'
            )
            
            if demographic_var in df.columns:
                activity_demo = pd.crosstab(df[demographic_var], df['activity_level'], normalize='index') * 100
                fig_activity_demo = px.bar(
                    activity_demo,
                    x=activity_demo.index,
                    y=activity_demo.columns,
                    title=f"Activity Level by {demographic_var.replace('_', ' ').title()}",
                    labels={'value': 'Percentage', 'variable': 'Activity Level'},
                    barmode='stack'
                )
                st.plotly_chart(fig_activity_demo, use_container_width=True)
    
    st.markdown("---")
    
    # Sedentary time analysis
    st.subheader("🪑 Sedentary Behavior Analysis")
    
    if 'sedentary_time' in df.columns:
        col1, col2 = st.columns(2)
        
        with col1:
            # Sedentary time distribution
            fig_sedentary_hist = px.histogram(
                df,
                x='sedentary_time',
                nbins=30,
                title="Distribution of Sedentary Time",
                labels={'sedentary_time': 'Sedentary Time (minutes/day)'},
                color_discrete_sequence=['#636efa']
            )
            st.plotly_chart(fig_sedentary_hist, use_container_width=True)
        
        with col2:
            # Sedentary time by demographic
            if 'age_group' in df.columns:
                sedentary_by_age = df.groupby('age_group')['sedentary_time'].mean().reset_index()
                fig_sedentary_age = px.bar(
                    sedentary_by_age,
                    x='age_group',
                    y='sedentary_time',
                    title="Average Sedentary Time by Age Group",
                    labels={'sedentary_time': 'Minutes/Day', 'age_group': 'Age Group'},
                    color='sedentary_time',
                    color_continuous_scale='reds'
                )
                st.plotly_chart(fig_sedentary_age, use_container_width=True)
    
    st.markdown("---")
    
    # Activity and BMI relationships
    st.subheader("⚖️ Activity Levels vs BMI")
    
    if all(col in df.columns for col in ['activity_level', 'bmi']):
        col1, col2 = st.columns(2)
        
        with col1:
            # BMI by activity level
            fig_bmi_activity = px.box(
                df,
                x='activity_level',
                y='bmi',
                title="BMI Distribution by Activity Level",
                color='activity_level'
            )
            # Add reference lines
            fig_bmi_activity.add_hline(y=25, line_dash="dash", line_color="green", 
                                     annotation_text="Normal Weight")
            fig_bmi_activity.add_hline(y=30, line_dash="dash", line_color="orange", 
                                     annotation_text="Obese Threshold")
            st.plotly_chart(fig_bmi_activity, use_container_width=True)
        
        with col2:
            # Sedentary time vs BMI scatter
            if 'sedentary_time' in df.columns:
                fig_sedentary_bmi = px.scatter(
                    df,
                    x='sedentary_time',
                    y='bmi',
                    title="BMI vs Sedentary Time",
                    trendline="lowess",
                    labels={'sedentary_time': 'Sedentary Time (min/day)', 'bmi': 'BMI'},
                    color='age_group' if 'age_group' in df.columns else None
                )
                st.plotly_chart(fig_sedentary_bmi, use_container_width=True)
        
        # Calculate average BMI by activity level for insights
        bmi_by_activity = df.groupby('activity_level')['bmi'].mean().sort_values()
        
        st.info(f"""
        **Activity Insights**: Through analyzing the charts above, we can observe patterns between physical activity levels and BMI. 
        The data shows that participants with [{(list(bmi_by_activity.index)[-1] if len(bmi_by_activity) > 0 else 'higher')}] activity levels 
        tend to have [{(list(bmi_by_activity.values)[-1] if len(bmi_by_activity) > 0 else 'higher')}] average BMI compared to those with 
        [{(list(bmi_by_activity.index)[0] if len(bmi_by_activity) > 0 else 'lower')}] activity levels. 
        Sedentary behavior appears to show a [{'positive' if df['sedentary_time'].corr(df['bmi']) > 0 else 'negative'}] correlation with BMI.
        """)
    
    # Weight change intent analysis
    st.markdown("---")
    st.subheader("🎯 Weight Change Intentions")
    
    if 'weight_change_intent' in df.columns:
        # Map weight change intent codes to meaningful labels
        intent_mapping = {
            1: "Lose Weight",
            2: "Gain Weight", 
            3: "Maintain Weight",
            4: "Not Trying"
        }
        
        df['weight_intent_label'] = df['weight_change_intent'].map(intent_mapping)
        
        col1, col2 = st.columns(2)
        
        with col1:
            intent_counts = df['weight_intent_label'].value_counts()
            fig_intent = px.pie(
                values=intent_counts.values,
                names=intent_counts.index,
                title="Weight Change Intentions",
                color_discrete_sequence=px.colors.qualitative.Set2
            )
            st.plotly_chart(fig_intent, use_container_width=True)
        
        with col2:
            # Weight intent by current BMI category
            if 'bmi_category' in df.columns:
                intent_bmi = pd.crosstab(df['bmi_category'], df['weight_intent_label'], normalize='index') * 100
                fig_intent_bmi = px.bar(
                    intent_bmi,
                    x=intent_bmi.index,
                    y=intent_bmi.columns,
                    title="Weight Intent by BMI Category",
                    labels={'value': 'Percentage', 'variable': 'Weight Intent'},
                    barmode='stack'
                )
                st.plotly_chart(fig_intent_bmi, use_container_width=True)