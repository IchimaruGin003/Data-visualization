import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.viz import create_nutrient_analysis

def show_nutrition(df):
    st.header("🍎 Nutrition & BMI Analysis")
    
    if df is None or df.empty:
        st.warning("No data available for analysis.")
        return
    
    # Nutrition overview metrics
    st.subheader("📊 Nutrition Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if 'total_calories' in df.columns:
            avg_calories = df['total_calories'].mean()
            st.metric("Average Daily Calories", f"{avg_calories:.0f}")
    
    with col2:
        if 'protein' in df.columns:
            avg_protein = df['protein'].mean()
            st.metric("Average Protein (g)", f"{avg_protein:.1f}")
    
    with col3:
        if 'sugar' in df.columns:
            avg_sugar = df['sugar'].mean()
            st.metric("Average Sugar (g)", f"{avg_sugar:.1f}")
    
    with col4:
        if 'fiber' in df.columns:
            avg_fiber = df['fiber'].mean()
            st.metric("Average Fiber (g)", f"{avg_fiber:.1f}")
    
    st.markdown("---")
    
    # Macronutrient analysis
    st.subheader("🥗 Macronutrient Distribution")
    
    if all(col in df.columns for col in ['protein_pct', 'carb_pct', 'fat_pct']):
        col1, col2 = st.columns(2)
        
        with col1:
            # Average macronutrient percentages
            avg_protein_pct = df['protein_pct'].mean()
            avg_carb_pct = df['carb_pct'].mean()
            avg_fat_pct = df['fat_pct'].mean()
            
            fig_macro_avg = go.Figure(data=[
                go.Bar(name='Protein', x=['Protein'], y=[avg_protein_pct], 
                      marker_color='#1f77b4'),
                go.Bar(name='Carbohydrates', x=['Carbs'], y=[avg_carb_pct], 
                      marker_color='#ff7f0e'),
                go.Bar(name='Fat', x=['Fat'], y=[avg_fat_pct], 
                      marker_color='#2ca02c')
            ])
            
            fig_macro_avg.update_layout(
                title="Average Macronutrient Distribution",
                yaxis_title="Percentage of Total Calories",
                showlegend=True
            )
            st.plotly_chart(fig_macro_avg, use_container_width=True)
        
        with col2:
            # Macronutrient distribution by BMI category
            if 'bmi_category' in df.columns:
                macro_by_bmi = df.groupby('bmi_category')[['protein_pct', 'carb_pct', 'fat_pct']].mean().reset_index()
                
                fig_macro_bmi = px.bar(
                    macro_by_bmi,
                    x='bmi_category',
                    y=['protein_pct', 'carb_pct', 'fat_pct'],
                    title="Macronutrient Distribution by BMI Category",
                    labels={'value': 'Percentage', 'variable': 'Macronutrient'},
                    barmode='group'
                )
                st.plotly_chart(fig_macro_bmi, use_container_width=True)
    
    st.markdown("---")
    
    # Nutrition and BMI relationships
    st.subheader("📈 Nutrition Metrics vs BMI")
    
    # Select nutrient for correlation analysis
    nutrient_options = ['total_calories', 'protein', 'carbs', 'fat', 'sugar', 'fiber']
    available_nutrients = [nut for nut in nutrient_options if nut in df.columns]
    
    if available_nutrients and 'bmi' in df.columns:
        selected_nutrient = st.selectbox(
            "Select nutrient to analyze relationship with BMI:",
            available_nutrients
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Scatter plot
            fig_scatter = px.scatter(
                df,
                x=selected_nutrient,
                y='bmi',
                title=f"BMI vs {selected_nutrient.replace('_', ' ').title()}",
                trendline="lowess",
                labels={selected_nutrient: selected_nutrient.replace('_', ' ').title(), 'bmi': 'BMI'}
            )
            st.plotly_chart(fig_scatter, use_container_width=True)
        
        with col2:
            # Calculate correlation
            correlation = df[selected_nutrient].corr(df['bmi'])
            
            # Box plot by BMI category
            if 'bmi_category' in df.columns:
                fig_box = px.box(
                    df,
                    x='bmi_category',
                    y=selected_nutrient,
                    title=f"{selected_nutrient.replace('_', ' ').title()} by BMI Category",
                    color='bmi_category'
                )
                st.plotly_chart(fig_box, use_container_width=True)
            
            st.metric(
                f"Correlation with BMI",
                f"{correlation:.3f}",
                "Positive" if correlation > 0 else "Negative" if correlation < 0 else "No correlation"
            )
    
    st.markdown("---")
    
    # Sugar and fiber analysis
    st.subheader("🍬 Sugar & Fiber Analysis")
    
    if all(col in df.columns for col in ['sugar', 'fiber', 'bmi']):
        col1, col2 = st.columns(2)
        
        with col1:
            # Sugar distribution by BMI category
            fig_sugar_bmi = px.box(
                df,
                x='bmi_category' if 'bmi_category' in df.columns else 'gender',
                y='sugar',
                title="Sugar Intake Distribution",
                color='bmi_category' if 'bmi_category' in df.columns else None
            )
            st.plotly_chart(fig_sugar_bmi, use_container_width=True)
        
        with col2:
            # Fiber distribution by BMI category
            fig_fiber_bmi = px.box(
                df,
                x='bmi_category' if 'bmi_category' in df.columns else 'gender',
                y='fiber',
                title="Fiber Intake Distribution",
                color='bmi_category' if 'bmi_category' in df.columns else None
            )
            st.plotly_chart(fig_fiber_bmi, use_container_width=True)
        
        # Insights
        st.info("""
        **By analyzing the chart above, it seems that we can only observe that among the three elements in people's diets, carbohydrates account for the largest proportion, fats the second, and proteins the least. 
        For underweight individuals, the proportion of carbohydrates is high while that of proteins is low. 
        Moreover, we initially thought we could observe the relationship between dietary patterns and BMI. 
        Interestingly, the data show that individuals with normal body weight actually have the highest median intake of sugar, fiber, and fat. 
        Perhaps we need further analysis to explore the optimal constant nutrient distribution for maintaining a healthy body weight.
        """)