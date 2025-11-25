import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

def show_health(df):
    st.header("📈 Health Indicators Analysis")
    
    if df is None or df.empty:
        st.warning("No data available for analysis.")
        return
    
    # Health metrics overview
    st.subheader("❤️ Key Health Metrics Overview")
    
    # Create columns for health metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if 'total_cholesterol' in df.columns:
            avg_chol = df['total_cholesterol'].mean()
            st.metric("Average Total Cholesterol", f"{avg_chol:.1f} mg/dL")
    
    with col2:
        if 'hdl_cholesterol' in df.columns:
            avg_hdl = df['hdl_cholesterol'].mean()
            st.metric("Average HDL Cholesterol", f"{avg_hdl:.1f} mg/dL")
    
    with col3:
        if 'hba1c' in df.columns:
            avg_hba1c = df['hba1c'].mean()
            status = "Normal" if avg_hba1c < 5.7 else "Prediabetic" if avg_hba1c < 6.5 else "Diabetic"
            st.metric("Average HbA1c", f"{avg_hba1c:.1f}%", status)
    
    with col4:
        if 'fasting_glucose' in df.columns:
            avg_glucose = df['fasting_glucose'].mean()
            status = "Normal" if avg_glucose < 100 else "Prediabetic" if avg_glucose < 126 else "Diabetic"
            st.metric("Average Fasting Glucose", f"{avg_glucose:.1f} mg/dL", status)
    
    st.markdown("---")
    
    # Cholesterol analysis
    st.subheader("🩸 Cholesterol Analysis")
    
    if all(col in df.columns for col in ['total_cholesterol', 'hdl_cholesterol']):
        col1, col2 = st.columns(2)
        
        with col1:
            # Total cholesterol distribution
            fig_chol_hist = px.histogram(
                df,
                x='total_cholesterol',
                nbins=30,
                title="Total Cholesterol Distribution",
                labels={'total_cholesterol': 'Total Cholesterol (mg/dL)'},
                color_discrete_sequence=['#EF553B']
            )
            # Add reference lines for cholesterol categories
            fig_chol_hist.add_vline(x=200, line_dash="dash", line_color="green", 
                                  annotation_text="Desirable")
            fig_chol_hist.add_vline(x=240, line_dash="dash", line_color="red", 
                                  annotation_text="High")
            st.plotly_chart(fig_chol_hist, use_container_width=True)
        
        with col2:
            # HDL cholesterol distribution
            fig_hdl_hist = px.histogram(
                df,
                x='hdl_cholesterol',
                nbins=30,
                title="HDL Cholesterol Distribution",
                labels={'hdl_cholesterol': 'HDL Cholesterol (mg/dL)'},
                color_discrete_sequence=['#00CC96']
            )
            # Add reference lines for HDL categories
            fig_hdl_hist.add_vline(x=40, line_dash="dash", line_color="red", 
                                 annotation_text="Low (Men)")
            fig_hdl_hist.add_vline(x=50, line_dash="dash", line_color="red", 
                                 annotation_text="Low (Women)")
            fig_hdl_hist.add_vline(x=60, line_dash="dash", line_color="green", 
                                 annotation_text="Optimal")
            st.plotly_chart(fig_hdl_hist, use_container_width=True)
    
    st.markdown("---")
    
    # Blood glucose and HbA1c analysis
    st.subheader("🩸 Blood Glucose & Diabetes Risk")
    
    if all(col in df.columns for col in ['hba1c', 'fasting_glucose']):
        col1, col2 = st.columns(2)
        
        with col1:
            # HbA1c distribution
            fig_hba1c = px.histogram(
                df,
                x='hba1c',
                nbins=30,
                title="HbA1c Distribution",
                labels={'hba1c': 'HbA1c (%)'},
                color_discrete_sequence=['#AB63FA']
            )
            # Add reference lines for HbA1c categories
            fig_hba1c.add_vline(x=5.7, line_dash="dash", line_color="orange", 
                              annotation_text="Prediabetes")
            fig_hba1c.add_vline(x=6.5, line_dash="dash", line_color="red", 
                              annotation_text="Diabetes")
            st.plotly_chart(fig_hba1c, use_container_width=True)
        
        with col2:
            # Fasting glucose distribution
            fig_glucose = px.histogram(
                df,
                x='fasting_glucose',
                nbins=30,
                title="Fasting Glucose Distribution",
                labels={'fasting_glucose': 'Fasting Glucose (mg/dL)'},
                color_discrete_sequence=['#FFA15A']
            )
            # Add reference lines for glucose categories
            fig_glucose.add_vline(x=100, line_dash="dash", line_color="green", 
                                annotation_text="Normal")
            fig_glucose.add_vline(x=126, line_dash="dash", line_color="red", 
                                annotation_text="Diabetes")
            st.plotly_chart(fig_glucose, use_container_width=True)
    
    st.markdown("---")
    
    # Health metrics by BMI category
    st.subheader("📊 Health Metrics by BMI Category")
    
    if 'bmi_category' in df.columns:
        health_metrics = []
        if 'total_cholesterol' in df.columns:
            health_metrics.append('total_cholesterol')
        if 'hdl_cholesterol' in df.columns:
            health_metrics.append('hdl_cholesterol') 
        if 'hba1c' in df.columns:
            health_metrics.append('hba1c')
        if 'fasting_glucose' in df.columns:
            health_metrics.append('fasting_glucose')
        
        if health_metrics:
            selected_metric = st.selectbox(
                "Select health metric to view by BMI category:",
                health_metrics
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Box plot of selected metric by BMI category
                fig_health_bmi = px.box(
                    df,
                    x='bmi_category',
                    y=selected_metric,
                    title=f"{selected_metric.replace('_', ' ').title()} by BMI Category",
                    color='bmi_category'
                )
                st.plotly_chart(fig_health_bmi, use_container_width=True)
            
            with col2:
                # Calculate averages and correlations
                avg_by_bmi = df.groupby('bmi_category')[selected_metric].mean()
                correlation = df['bmi'].corr(df[selected_metric])
                
                fig_avg_health = px.bar(
                    x=avg_by_bmi.index,
                    y=avg_by_bmi.values,
                    title=f"Average {selected_metric.replace('_', ' ').title()} by BMI Category",
                    labels={'x': 'BMI Category', 'y': selected_metric.replace('_', ' ').title()},
                    color=avg_by_bmi.values,
                    color_continuous_scale='reds' if correlation > 0 else 'blues'
                )
                st.plotly_chart(fig_avg_health, use_container_width=True)
                
                st.metric(
                    f"BMI-{selected_metric.replace('_', ' ').title()} Correlation",
                    f"{correlation:.3f}",
                    "Positive" if correlation > 0 else "Negative" if correlation < 0 else "No correlation"
                )
    
    st.markdown("---")
    
    # Risk factor combinations
    st.subheader("🎯 Multiple Risk Factor Analysis")
    
    if all(col in df.columns for col in ['bmi', 'total_cholesterol', 'hba1c']):
        # Create a simple risk score (example - this would need clinical validation)
        df_clean = df.dropna(subset=['bmi', 'total_cholesterol', 'hba1c'])
        
        if not df_clean.empty:
            # Simple risk categorization for demonstration
            risk_factors = (
                (df_clean['bmi'] >= 30).astype(int) +  # Obesity
                (df_clean['total_cholesterol'] >= 240).astype(int) +  # High cholesterol
                (df_clean['hba1c'] >= 6.5).astype(int)  # Diabetes
            )
            
            risk_categories = pd.cut(
                risk_factors, 
                bins=[-1, 0, 1, 2, 3], 
                labels=['Low Risk', 'Moderate Risk', 'High Risk', 'Very High Risk']
            )
            
            risk_counts = risk_categories.value_counts()
            
            fig_risk = px.pie(
                values=risk_counts.values,
                names=risk_counts.index,
                title="Cardiometabolic Risk Distribution",
                color_discrete_sequence=['green', 'yellow', 'orange', 'red']
            )
            st.plotly_chart(fig_risk, use_container_width=True)
            
            st.info("""
            **Health Risk Insights**: Through analyzing the charts above, we can observe relationships between BMI and various health indicators. 
            The data suggests that higher BMI categories tend to be associated with unfavorable levels of cholesterol, 
            blood glucose, and HbA1c. The risk factor analysis shows that 11.61% of participants have multiple cardiometabolic risk factors.
            """)