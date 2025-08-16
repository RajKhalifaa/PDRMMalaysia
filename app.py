import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from enhanced_ml_models import ComprehensiveMLManager
from dashboard_components import DashboardComponents
from news_analytics import MalaysiaNewsAnalytics
from ml_performance_dashboard import render_ml_performance_dashboard
from comprehensive_pdrm_data_generator import ComprehensivePDRMDataGenerator
from malaysia_news_scraper import MalaysiaNewsScrapser
from realistic_social_media_generator import RealisticSocialMediaGenerator
from pretrained_ml_models import get_pretrained_models
import os
import json
import traceback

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
def load_comprehensive_pdrm_data():
    """Load comprehensive PDRM social media data"""
    try:
        # Load main dataset
        data = pd.read_csv('pdrm_social_data.csv')
        
        # Load metadata with error handling
        try:
            with open('pdrm_social_data_metadata.json', 'r', encoding='utf-8') as f:
                metadata = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load metadata file: {e}")
            # Generate basic metadata from data
            metadata = {
                'generated_at': datetime.now().isoformat(),
                'total_posts': len(data),
                'platforms': list(data['platform'].unique()) if 'platform' in data.columns else [],
                'data_quality': {'completeness': 95.0, 'unique_users': len(data['username'].unique()) if 'username' in data.columns else 0}
            }
            
        return data, metadata
    except FileNotFoundError:
        return None, None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None, None

@st.cache_data
def generate_comprehensive_dataset():
    """Generate comprehensive PDRM dataset if not exists"""
    try:
        generator = ComprehensivePDRMDataGenerator()
        df = generator.generate_comprehensive_dataset(num_posts=2500)
        data_file, metadata_file = generator.save_dataset_with_metadata(df)
        return df, data_file, metadata_file
    except Exception as e:
        st.error(f"Error generating dataset: {str(e)}")
        return None, None, None

# Initialize comprehensive session state
if 'social_data' not in st.session_state:
    data, metadata = load_comprehensive_pdrm_data()
    if data is None:
        # Generate new dataset if not found
        st.info("📊 Generating comprehensive PDRM dataset...")
        data, data_file, metadata_file = generate_comprehensive_dataset()
        if data is not None and metadata_file:
            with open(metadata_file, 'r', encoding='utf-8') as f:
                metadata = json.load(f)
    
    st.session_state.social_data = data
    st.session_state.data_metadata = metadata
    st.session_state.data_loaded = data is not None

# Initialize pre-trained ML models
if 'pretrained_ml' not in st.session_state:
    st.session_state.pretrained_ml = get_pretrained_models()
    st.session_state.models_ready = False
    st.session_state.ml_performance_data = st.session_state.pretrained_ml.get_performance_data()

# Load or train models
if st.session_state.data_loaded and not st.session_state.models_ready:
    if st.session_state.pretrained_ml.load_pretrained_models():
        st.session_state.models_ready = True
        # Apply predictions to existing data if models are loaded
        if 'sentiment' not in st.session_state.social_data.columns:
            texts = st.session_state.social_data['content'].tolist()
            sentiments, categories = st.session_state.pretrained_ml.predict_sentiment_and_content(texts)
            st.session_state.social_data['sentiment'] = sentiments
            st.session_state.social_data['category'] = categories

if 'news_data' not in st.session_state:
    st.session_state.news_data = None
    st.session_state.news_loaded = False

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🚔 PDRM Social Media Analytics Dashboard</h1>
        <p>Royal Malaysia Police - Comprehensive Social Media Monitoring & Analysis System</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create three tabs as requested
    tab1, tab2, tab3 = st.tabs([
        "📱 Social Media Analytics", 
        "📰 News Analytics", 
        "🤖 ML Models Performance"
    ])
    
    with tab1:
        render_social_media_dashboard()
    
    with tab2:
        render_news_analytics_dashboard()
    
    with tab3:
        render_ml_models_performance_dashboard()

def render_social_media_dashboard():
    """Render comprehensive social media analytics dashboard"""
    
    # Sidebar
    st.sidebar.title("🔧 Dashboard Controls")
    
    # Data Information Section  
    st.sidebar.header("📊 Data Information")
    
    if st.session_state.data_loaded and st.session_state.data_metadata:
        metadata = st.session_state.data_metadata
        st.sidebar.info(f"""
        **Dataset Statistics:**
        - **Total Posts:** {metadata['total_posts']:,}
        - **States Covered:** {metadata['total_states']}
        - **Date Range:** {metadata['date_range']['start'][:10]} to {metadata['date_range']['end'][:10]}
        - **Platforms:** {len(metadata['platforms'])}
        - **Generated:** {metadata['generated_at'][:16]}
        """)
        
        # Show comprehensive data quality metrics
        if 'data_quality' in metadata:
            quality = metadata['data_quality']
            st.sidebar.success(f"""
            **Data Quality:**
            - **Completeness:** {quality['completeness']:.1f}%
            - **Unique Users:** {quality['unique_users']:,}
            - **Avg Post Length:** {quality['avg_post_length']:.0f} chars
            """)
    
    # ML Models Status Section
    st.sidebar.header("🤖 ML Models Status")
    
    if st.session_state.data_loaded:
        if not st.session_state.models_ready:
            if st.sidebar.button("🚀 Train ML Models (First Time)", type="primary"):
                train_pretrained_models()
        else:
            st.sidebar.success("✅ ML Models Ready!")
            
            if st.sidebar.button("🔄 Retrain Models", type="secondary"):
                train_pretrained_models()
            
            # Show performance summary
            if st.session_state.ml_performance_data:
                training_summary = st.session_state.ml_performance_data.get('training_summary', {})
                
                sentiment_f1 = training_summary.get('sentiment_analysis', {}).get('best_f1', 0)
                content_f1 = training_summary.get('content_classification', {}).get('best_f1', 0)
                
                st.sidebar.info(f"""
                **Model Performance:**
                - **Sentiment F1:** {sentiment_f1:.3f}
                - **Content F1:** {content_f1:.3f}
                """)
    
    # Dataset regeneration option
    if st.sidebar.button("🔄 Generate New Dataset", type="secondary"):
        with st.spinner("Generating new comprehensive PDRM dataset..."):
            try:
                # Clear cache and regenerate
                st.cache_data.clear()
                data, data_file, metadata_file = generate_comprehensive_dataset()
                if data is not None and metadata_file:
                    with open(metadata_file, 'r', encoding='utf-8') as f:
                        metadata = json.load(f)
                    
                    st.session_state.social_data = data
                    st.session_state.data_metadata = metadata
                    st.session_state.models_ready = False
                    st.success("✅ New dataset generated successfully!")
                    st.rerun()
            except Exception as e:
                st.error(f"Error generating new dataset: {str(e)}")

    # Enhanced filtering options
    if st.session_state.data_loaded:
        st.sidebar.header("📊 Data Filters")
        
        # Date range filter
        min_date = pd.to_datetime(st.session_state.social_data['timestamp']).min().date()
        max_date = pd.to_datetime(st.session_state.social_data['timestamp']).max().date()
        
        date_range = st.sidebar.date_input(
            "📅 Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date
        )
        
        # Platform filter
        platforms = st.session_state.social_data['platform'].unique()
        selected_platforms = st.sidebar.multiselect(
            "📱 Platforms",
            platforms,
            default=platforms
        )
        
        # State filter (new comprehensive feature)
        if 'state' in st.session_state.social_data.columns:
            states = sorted(st.session_state.social_data['state'].unique())
            selected_states = st.sidebar.multiselect(
                "🗺️ Malaysian States",
                states,
                default=states[:5] if len(states) > 5 else states  # Default to first 5 for performance
            )
        else:
            selected_states = []
        
        # Sentiment filter (if models are ready)
        if st.session_state.models_ready and 'sentiment' in st.session_state.social_data.columns:
            sentiments = st.session_state.social_data['sentiment'].unique()
            selected_sentiments = st.sidebar.multiselect(
                "💭 Sentiment",
                sentiments,
                default=sentiments
            )
        else:
            selected_sentiments = []
        
        # Apply filters
        filtered_data = st.session_state.social_data.copy()
        
        # Ensure filtered_data remains a DataFrame
        if not isinstance(filtered_data, pd.DataFrame):
            filtered_data = pd.DataFrame(filtered_data)
        
        # Date filter
        if len(date_range) == 2:
            filtered_data = filtered_data[
                (pd.to_datetime(filtered_data['timestamp']).dt.date >= date_range[0]) &
                (pd.to_datetime(filtered_data['timestamp']).dt.date <= date_range[1])
            ]
        
        # Platform filter
        if selected_platforms and len(selected_platforms) > 0:
            filtered_data = filtered_data[filtered_data['platform'].isin(selected_platforms)]
        
        # State filter
        if selected_states and len(selected_states) > 0 and 'state' in filtered_data.columns:
            filtered_data = filtered_data[filtered_data['state'].isin(selected_states)]
        
        # Sentiment filter
        if selected_sentiments and len(selected_sentiments) > 0 and 'sentiment' in filtered_data.columns:
            filtered_data = filtered_data[filtered_data['sentiment'].isin(selected_sentiments)]
        
        # Show filter results
        st.sidebar.info(f"**Filtered Results:** {len(filtered_data):,} posts")
    
    else:
        filtered_data = None

    # Main Dashboard Content
    if not st.session_state.data_loaded:
        st.markdown("""
        <div style="text-align: center; padding: 3rem; background: #f8f9fa; border-radius: 10px; margin: 2rem 0;">
            <h3 style="color: #6c757d;">📊 PDRM Social Media Analytics</h3>
            <p style="color: #6c757d; margin: 1rem 0;">No dataset available. Generate a comprehensive PDRM dataset to begin analysis.</p>
            <p style="font-size: 0.9rem; color: #868e96;">The dataset will include realistic social media posts from all Malaysian states with PDRM-focused content.</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # Data overview section
    st.markdown("### 📊 Dataset Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Posts", f"{len(st.session_state.social_data):,}")
    with col2:
        if 'state' in st.session_state.social_data.columns:
            st.metric("States Covered", len(st.session_state.social_data['state'].unique()))
    with col3:
        st.metric("Platforms", len(st.session_state.social_data['platform'].unique()))
    with col4:
        if 'user_type' in st.session_state.social_data.columns:
            st.metric("User Types", len(st.session_state.social_data['user_type'].unique()))
    
    # ML Models Status
    if not st.session_state.models_ready:
        st.warning("""
        🤖 **ML Models Not Ready Yet**
        
        Click "Train ML Models (First Time)" in the sidebar to set up sentiment analysis and content classification.
        This only needs to be done once - the models will be saved for future use.
        """)
        
        # Show basic dashboard without ML predictions
        dashboard = DashboardComponents()
        dashboard.render_main_dashboard(filtered_data)
        
    else:
        # Full dashboard with ML predictions
        dashboard = DashboardComponents()
        dashboard.render_main_dashboard(filtered_data)
    
    # Export functionality
    st.sidebar.header("📁 Export Data")
    if filtered_data is not None and len(filtered_data) > 0 and isinstance(filtered_data, pd.DataFrame):
        csv_data = filtered_data.to_csv(index=False)
        st.sidebar.download_button(
            label="📥 Download Filtered Data (CSV)",
            data=csv_data,
            file_name=f"pdrm_social_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

def train_pretrained_models():
    """Train and save ML models for future use"""
    if not st.session_state.data_loaded:
        st.error("No data available for training")
        return
    
    try:
        # Prepare training data
        texts = st.session_state.social_data['content'].tolist()
        
        # Train and save models
        success = st.session_state.pretrained_ml.train_and_save_models(texts)
        
        if success:
            # Apply predictions to dataset
            sentiments, categories = st.session_state.pretrained_ml.predict_sentiment_and_content(texts)
            
            # Update dataset with predictions
            st.session_state.social_data['sentiment'] = sentiments
            st.session_state.social_data['category'] = categories
            
            # Update status
            st.session_state.models_ready = True
            
            # Save updated dataset
            st.session_state.social_data.to_csv('pdrm_social_data.csv', index=False)
            
            st.success("✅ ML models trained and saved successfully!")
            st.rerun()
        
    except Exception as e:
        st.error(f"Error during ML training: {str(e)}")
        st.error("Full error details:")
        st.code(traceback.format_exc())

def render_news_analytics_dashboard():
    """Render news analytics dashboard with real web scraping"""
    st.markdown("### 📰 Malaysian News Analytics")
    
    # Load or scrape news data
    if not st.session_state.news_loaded:
        if st.button("🌐 Scrape Latest Malaysian News", type="primary"):
            with st.spinner("Scraping latest Malaysian news from multiple sources..."):
                try:
                    scraper = MalaysiaNewsScrapser()
                    news_df = scraper.scrape_latest_malaysia_news(max_articles=12)
                    
                    if len(news_df) > 0:
                        st.session_state.news_data = news_df
                        st.session_state.news_loaded = True
                        st.success(f"✅ Successfully scraped {len(news_df)} Malaysian news articles")
                        st.rerun()
                    else:
                        st.error("No news articles could be scraped")
                        
                except Exception as e:
                    st.error(f"Error scraping news: {str(e)}")
        
        st.info("""
        📰 **Latest Malaysian News Analysis**
        
        Click the button above to scrape the latest Malaysian news from multiple sources including:
        - Malay Mail
        - Free Malaysia Today  
        - The Star
        - New Straits Times
        - Bernama
        
        After scraping, you'll see news articles with relevant links and social media analytics.
        """)
        return
    
    # Show news analytics if data is loaded
    if st.session_state.news_data is not None:
        news_analytics = MalaysiaNewsAnalytics()
        news_analytics.render_news_dashboard()
        
        # Option to refresh news
        if st.sidebar.button("🔄 Refresh News Data"):
            st.session_state.news_loaded = False
            st.rerun()

def render_ml_models_performance_dashboard():
    """Render ML models performance comparison dashboard"""
    render_ml_performance_dashboard(st.session_state.ml_performance_data)

if __name__ == "__main__":
    main()
