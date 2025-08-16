import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from data_generator import SocialMediaDataGenerator
from ml_models import SentimentAnalyzer, ContentClassifier
from dashboard_components import DashboardComponents
from utils import export_to_csv, format_number
import os

# Page configuration
st.set_page_config(
    page_title="PDRM Social Media Analytics Dashboard",
    page_icon="🚔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional government styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1f4e79 0%, #2d5aa0 100%);
        padding: 1rem;
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #1f4e79;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .alert-box {
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_generated' not in st.session_state:
    st.session_state.data_generated = False
if 'social_data' not in st.session_state:
    st.session_state.social_data = None
if 'models_trained' not in st.session_state:
    st.session_state.models_trained = False

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🚔 PDRM Social Media Analytics Dashboard</h1>
        <p>Royal Malaysia Police - Social Media Monitoring & Sentiment Analysis System</p>
    </div>
    """, unsafe_allow_html=True)

    # Sidebar
    st.sidebar.title("🔧 Dashboard Controls")
    
    # Data Generation Section
    st.sidebar.header("📊 Data Management")
    
    if st.sidebar.button("🔄 Generate New Dataset", type="primary"):
        with st.spinner("Generating realistic social media data..."):
            generator = SocialMediaDataGenerator()
            st.session_state.social_data = generator.generate_comprehensive_dataset()
            st.session_state.data_generated = True
            st.session_state.models_trained = False
        st.sidebar.success("✅ Dataset generated successfully!")
        st.rerun()

    if st.sidebar.button("🤖 Train ML Models") and st.session_state.data_generated:
        with st.spinner("Training sentiment analysis and classification models..."):
            # Initialize ML components
            sentiment_analyzer = SentimentAnalyzer()
            content_classifier = ContentClassifier()
            
            # Prepare data for training
            texts = st.session_state.social_data['content'].tolist()
            
            # Train models
            sentiment_analyzer.train(texts)
            content_classifier.train(texts)
            
            # Apply predictions to dataset
            st.session_state.social_data['sentiment'] = sentiment_analyzer.predict(texts)
            st.session_state.social_data['category'] = content_classifier.predict(texts)
            st.session_state.models_trained = True
            
        st.sidebar.success("✅ ML models trained successfully!")
        st.rerun()

    # Date range filter
    st.sidebar.header("📅 Date Range Filter")
    if st.session_state.data_generated:
        min_date = pd.to_datetime(st.session_state.social_data['timestamp']).min().date()
        max_date = pd.to_datetime(st.session_state.social_data['timestamp']).max().date()
        
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
        
        # Platform filter
        st.sidebar.header("📱 Platform Filter")
        platforms = st.session_state.social_data['platform'].unique()
        selected_platforms = st.sidebar.multiselect(
            "Select Platforms",
            platforms,
            default=platforms
        )
        
        # Filter data
        filtered_data = st.session_state.social_data[
            (pd.to_datetime(st.session_state.social_data['timestamp']).dt.date >= date_range[0]) &
            (pd.to_datetime(st.session_state.social_data['timestamp']).dt.date <= date_range[1]) &
            (st.session_state.social_data['platform'].isin(selected_platforms))
        ]
    else:
        filtered_data = None

    # Main Dashboard Content
    if not st.session_state.data_generated:
        st.markdown("""
        <div class="alert-box">
            <h3>⚠️ Getting Started</h3>
            <p>Welcome to the PDRM Social Media Analytics Dashboard. To begin analysis:</p>
            <ol>
                <li>Click "Generate New Dataset" in the sidebar to create realistic social media data</li>
                <li>Train the ML models for sentiment analysis and content classification</li>
                <li>Explore the comprehensive analytics and insights</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        # Show sample dashboard structure
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Mentions", "---", "---")
        with col2:
            st.metric("Positive Sentiment", "---", "---")
        with col3:
            st.metric("Active Platforms", "---", "---")
        with col4:
            st.metric("Avg. Engagement", "---", "---")
            
        st.info("📈 Professional charts and analytics will appear here once data is generated and models are trained.")
        
    elif not st.session_state.models_trained:
        st.warning("🤖 Please train the ML models to see sentiment analysis and classification results.")
        
        # Show basic data statistics
        st.header("📊 Raw Data Overview")
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Posts", len(st.session_state.social_data))
        with col2:
            st.metric("Platforms", st.session_state.social_data['platform'].nunique())
        with col3:
            st.metric("Date Range", f"{st.session_state.social_data['timestamp'].min()[:10]} to {st.session_state.social_data['timestamp'].max()[:10]}")
        with col4:
            st.metric("Avg. Engagement", f"{st.session_state.social_data['engagement_score'].mean():.1f}")
            
    else:
        # Full Dashboard
        dashboard = DashboardComponents()
        dashboard.render_main_dashboard(filtered_data)
        
        # Export functionality
        st.sidebar.header("📋 Export Data")
        if st.sidebar.button("📥 Export to CSV"):
            csv_data = export_to_csv(filtered_data)
            st.sidebar.download_button(
                label="Download CSV Report",
                data=csv_data,
                file_name=f"pdrm_social_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )

if __name__ == "__main__":
    main()
