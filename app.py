import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from ml_models import SentimentAnalyzer, ContentClassifier
from dashboard_components import DashboardComponents
from news_analytics import MalaysiaNewsAnalytics
from utils import export_to_csv, format_number
import os
import json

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

@st.cache_data
def load_pdrm_data():
    """Load pre-generated PDRM social media data"""
    try:
        # Load main dataset
        data = pd.read_csv('pdrm_social_data.csv')
        
        # Load metadata
        with open('pdrm_data_metadata.json', 'r', encoding='utf-8') as f:
            metadata = json.load(f)
            
        return data, metadata
    except FileNotFoundError:
        st.error("⚠️ Pre-generated data not found. Please contact administrator.")
        return None, None

# Initialize session state
if 'social_data' not in st.session_state:
    data, metadata = load_pdrm_data()
    st.session_state.social_data = data
    st.session_state.data_metadata = metadata
    st.session_state.data_loaded = data is not None
if 'models_trained' not in st.session_state:
    # Check if data already has ML predictions
    if st.session_state.social_data is not None and 'sentiment' in st.session_state.social_data.columns:
        st.session_state.models_trained = True
    else:
        st.session_state.models_trained = False

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🚔 PDRM Social Media Analytics Dashboard</h1>
        <p>Royal Malaysia Police - Social Media Monitoring & Sentiment Analysis System</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create tabs
    tab1, tab2 = st.tabs(["📊 Social Media Analytics", "📰 News Analytics"])
    
    with tab1:
        render_social_media_dashboard()
    
    with tab2:
        news_analytics = MalaysiaNewsAnalytics()
        news_analytics.render_news_dashboard()

def render_social_media_dashboard():

    # Sidebar
    st.sidebar.title("🔧 Dashboard Controls")
    
    # Data Information Section  
    st.sidebar.header("📊 Data Information")
    
    if st.session_state.data_loaded and st.session_state.data_metadata:
        metadata = st.session_state.data_metadata
        st.sidebar.info(f"""
        **Dataset Statistics:**
        - **Total Posts:** {metadata['total_posts']:,}
        - **Date Range:** {metadata['date_range']['start'][:10]} to {metadata['date_range']['end'][:10]}
        - **Platforms:** {len(metadata['platforms'])}
        - **Generated:** {metadata['generated_at'][:16]}
        """)
        
        # Display model performance if available
        if 'model_performance' in metadata:
            st.sidebar.success(f"""
            **ML Model Performance:**
            - **Sentiment:** {metadata['model_performance']['sentiment_accuracy']:.1%}
            - **Classification:** {metadata['model_performance']['content_accuracy']:.1%}
            """)
    
    if not st.session_state.models_trained and st.session_state.data_loaded:
        if st.sidebar.button("🤖 Retrain ML Models", type="secondary"):
            with st.spinner("Retraining ML models with current data..."):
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
                
            st.sidebar.success("✅ ML models retrained successfully!")
            st.rerun()

    # Date range filter
    st.sidebar.header("📅 Date Range Filter")
    if st.session_state.data_loaded:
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
    if not st.session_state.data_loaded:
        st.error("""
        ❌ **Data Loading Error**
        
        The pre-generated PDRM social media dataset could not be loaded. 
        Please contact the system administrator to regenerate the dataset.
        """)
        st.stop()
        
    elif not st.session_state.models_trained:
        st.info("""
        🤖 **ML Models Ready**
        
        The dataset is loaded with pre-trained ML predictions. You can explore the full analytics dashboard below, 
        or retrain the models using the sidebar if needed.
        """)
        
        # Auto-load full dashboard even without retraining
        st.session_state.models_trained = True
        st.rerun()
        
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
