import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Color scheme for consistent styling
COLOR_SCHEME = {
    'primary': '#1f77b4',
    'secondary': '#ff7f0e', 
    'tertiary': '#2ca02c',
    'quaternary': '#d62728',
    'gray': '#7f7f7f'
}

def create_bmi_distribution(df, demographic_var='gender'):
    """
    Create BMI distribution plot by demographic variable
    """
    if df.empty or demographic_var not in df.columns:
        return None
    
    fig = px.box(
        df, 
        x=demographic_var, 
        y='bmi',
        title=f"BMI Distribution by {demographic_var.replace('_', ' ').title()}",
        color=demographic_var,
        color_discrete_sequence=[COLOR_SCHEME['primary'], COLOR_SCHEME['secondary']]
    )
    
    # Add reference lines for BMI categories
    fig.add_hline(y=18.5, line_dash="dash", line_color="green", annotation_text="Underweight")
    fig.add_hline(y=25, line_dash="dash", line_color="blue", annotation_text="Normal")
    fig.add_hline(y=30, line_dash="dash", line_color="orange", annotation_text="Overweight")
    fig.add_hline(y=35, line_dash="dash", line_color="red", annotation_text="Obese")
    
    fig.update_layout(
        xaxis_title=demographic_var.replace('_', ' ').title(),
        yaxis_title="BMI",
        showlegend=False
    )
    
    return fig

def create_nutrient_analysis(df):
    """
    Create macronutrient distribution analysis
    """
    if df.empty or not all(col in df.columns for col in ['protein_pct', 'carb_pct', 'fat_pct']):
        return None
    
    # Create summary statistics
    nutrient_means = df[['protein_pct', 'carb_pct', 'fat_pct']].mean()
    
    fig = go.Figure(data=[
        go.Bar(name='Protein', x=['Protein'], y=[nutrient_means['protein_pct']], 
               marker_color=COLOR_SCHEME['primary']),
        go.Bar(name='Carbs', x=['Carbs'], y=[nutrient_means['carb_pct']], 
               marker_color=COLOR_SCHEME['secondary']),
        go.Bar(name='Fat', x=['Fat'], y=[nutrient_means['fat_pct']], 
               marker_color=COLOR_SCHEME['tertiary'])
    ])
    
    fig.update_layout(
        title="Average Macronutrient Distribution",
        yaxis_title="Percentage of Total Calories",
        barmode='group'
    )
    
    return fig

def create_demographic_analysis(df, group_by='race'):
    """
    Create demographic analysis charts
    """
    if df.empty or group_by not in df.columns:
        return None
    
    demographic_counts = df[group_by].value_counts()
    
    fig = px.pie(
        values=demographic_counts.values,
        names=demographic_counts.index,
        title=f"Distribution by {group_by.replace('_', ' ').title()}",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    return fig