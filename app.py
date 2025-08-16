import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
from src.enhanced_ml_models import ComprehensiveMLManager
from src.dashboard_components import DashboardComponents
from src.news_analytics import MalaysiaNewsAnalytics
from src.ml_performance_dashboard import render_ml_performance_dashboard
from scripts.comprehensive_pdrm_data_generator import ComprehensivePDRMDataGenerator
from src.malaysia_news_scraper import MalaysiaNewsScrapser
from scripts.realistic_social_media_generator import RealisticSocialMediaGenerator
from src.pretrained_ml_models import get_pretrained_models
from scripts.ai_assistant import get_ai_assistant, get_report_generator
from src.enhanced_word_report_generator import get_enhanced_report_generator
import os
import json
import traceback
import base64


def get_logo_base64():
    """Load and encode the PDRM logo as base64"""
    try:
        with open("assets/pdrm-logo.png", "rb") as f:
            logo_bytes = f.read()
            logo_base64 = base64.b64encode(logo_bytes).decode()
            return logo_base64
    except Exception as e:
        print(f"Could not load logo: {str(e)}")
        return ""


def get_background_base64():
    """Load and encode the background image as base64"""
    try:
        with open("assets/background_image.png", "rb") as f:
            bg_bytes = f.read()
            bg_base64 = base64.b64encode(bg_bytes).decode()
            return bg_base64
    except Exception as e:
        print(f"Could not load background image: {str(e)}")
        return ""


# Configure Streamlit page

# Page configuration
st.set_page_config(
    page_title="PDRM Social Media Analytics Dashboard",
    page_icon="🚔",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for professional government styling with background and modern effects
st.markdown(
    f"""
<style>
    /* Background Image Setup */
    .stApp {{
        background-image: url("data:image/png;base64,{get_background_base64()}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
    
    /* Main content overlay for better readability */
    .main {{
        background: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 15px;
        margin: 20px;
        padding: 20px;
        box-shadow: 0 8px 32px rgba(31, 78, 121, 0.15);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }}
    
    /* Header with glass morphism effect */
    .main-header {{
        background: rgba(31, 78, 121, 0.85);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        padding: 1.5rem;
        color: white;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        box-shadow: 0 8px 32px rgba(31, 78, 121, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }}
    
    .main-header img {{
        height: 50px;
        width: auto;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.3));
    }}
    
    .main-header .header-text {{
        flex: 1;
        text-shadow: 0 2px 4px rgba(0,0,0,0.3);
    }}
    
    /* Enhanced metric cards with glass morphism */
    .metric-card {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 1rem;
        border-radius: 12px;
        border-left: 4px solid #1f4e79;
        box-shadow: 0 4px 20px rgba(0,0,0,0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        transition: all 0.3s ease;
    }}
    
    .metric-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 30px rgba(31, 78, 121, 0.2);
        background: rgba(255, 255, 255, 0.98);
    }}
    
    /* Category boxes - keeping original functionality */
    .category-box {{
        background: rgba(248, 249, 250, 0.95);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 2px solid rgba(222, 226, 230, 0.8);
        border-radius: 12px;
        padding: 15px;
        margin: 10px 5px;
        transition: all 0.3s ease;
        cursor: pointer;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        text-align: center;
    }}
    
    .category-box:hover {{
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(31, 78, 121, 0.2);
        border-color: #1f4e79;
        background: rgba(255, 255, 255, 0.98);
    }}
    
    .category-box .category-title {{
        font-size: 16px;
        font-weight: bold;
        color: #1f4e79;
        margin-bottom: 8px;
    }}
    
    .category-box .category-count {{
        font-size: 24px;
        font-weight: bold;
        color: #2d5aa0;
        margin-bottom: 5px;
    }}
    
    .category-box .category-percentage {{
        font-size: 12px;
        color: #6c757d;
        font-weight: 500;
    }}
    
    /* Enhanced KPI boxes with glass effect and shimmer */
    .kpi-box {{
        background: rgba(255, 255, 255, 0.88);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(45, 90, 160, 0.25);
        border-radius: 18px;
        padding: 25px 20px;
        margin: 8px;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        box-shadow: 0 6px 20px rgba(0,0,0,0.06);
        text-align: center;
        position: relative;
        overflow: hidden;
        color: #2c3e50;
    }}
    
    .kpi-box::before {{
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transition: left 0.5s;
    }}
    
    .kpi-box:hover::before {{
        left: 100%;
    }}
    
    .kpi-box:hover {{
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 12px 35px rgba(31, 78, 121, 0.2);
        border-color: #1f4e79;
        background: rgba(255, 255, 255, 0.93);
    }}
    
    .kpi-box .kpi-title {{
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 10px;
        color: #1a1a1a;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        text-shadow: 0 1px 2px rgba(255,255,255,0.3);
    }}
    
    .kpi-box .kpi-value {{
        font-size: 28px;
        font-weight: bold;
        margin-bottom: 8px;
        color: #0d1b2a;
        text-shadow: 0 1px 3px rgba(255,255,255,0.4);
    }}
    
    .kpi-box .kpi-delta {{
        font-size: 12px;
        font-weight: 500;
        color: #2c3e50;
        text-shadow: 0 1px 2px rgba(255,255,255,0.3);
    }}
    
    /* Overview boxes with glass effect */
    .overview-box {{
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 1px solid rgba(31, 78, 121, 0.2);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 5px;
        transition: all 0.3s ease;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        text-align: center;
    }}
    
    .overview-box:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(31, 78, 121, 0.15);
        border-color: #1f4e79;
        background: rgba(255, 255, 255, 0.95);
    }}
    
    .overview-box .overview-title {{
        font-size: 13px;
        font-weight: bold;
        color: #1f4e79;
        margin-bottom: 8px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .overview-box .overview-value {{
        font-size: 26px;
        font-weight: bold;
        color: #2d5aa0;
        margin-bottom: 6px;
        text-shadow: 0 1px 2px rgba(0,0,0,0.1);
    }}
    
    .overview-box .overview-detail {{
        font-size: 11px;
        color: #6c757d;
        font-weight: 500;
    }}
    
    /* Enhanced alert box with glass effect */
    .alert-box {{
        background: rgba(255, 243, 205, 0.9);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 1px solid rgba(255, 234, 167, 0.8);
        border-radius: 12px;
        padding: 1rem;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }}
    
    /* Streamlit specific enhancements */
    .stTabs [data-baseweb="tab-list"] {{
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 10px;
        padding: 5px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }}
    
    .stTabs [data-baseweb="tab"] {{
        background: transparent;
        border-radius: 8px;
        transition: all 0.3s ease;
    }}
    
    .stTabs [data-baseweb="tab"]:hover {{
        background: rgba(31, 78, 121, 0.1);
    }}
    
    /* Sidebar enhancements */
    .css-1d391kg {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
    }}
    
    /* Content container enhancements */
    .block-container {{
        background: rgba(255, 255, 255, 0.02);
        border-radius: 15px;
        padding: 2rem 1rem;
    }}
    
    /* Navigation and Text Readability Enhancements */
    
    /* Main content areas with very subtle light tint */
    .stMarkdown, .element-container, .stDataFrame {{
        background: rgba(252, 253, 254, 0.85) !important;
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border-radius: 10px;
        padding: 15px;
        margin: 8px 0;
        border: 1px solid rgba(31, 78, 121, 0.08);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.04);
        transition: all 0.3s ease;
    }}
    
    .stMarkdown:hover, .element-container:hover {{
        background: rgba(255, 255, 255, 0.9) !important;
        box-shadow: 0 6px 20px rgba(31, 78, 121, 0.08);
    }}
    
    /* Text elements with enhanced readability */
    .stMarkdown p, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, 
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6, .stMarkdown div {{
        color: #4b5563 !important;
        text-shadow: none;
        font-weight: 500;
        line-height: 1.6;
    }}
    
    /* Navigation section backgrounds with minimal tint */
    .trending-section, .recent-activity-section, .news-section {{
        background: rgba(251, 252, 253, 0.8);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        border: 1px solid rgba(31, 78, 121, 0.1);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.03);
        transition: all 0.3s ease;
    }}
    
    .trending-section:hover, .recent-activity-section:hover, .news-section:hover {{
        background: rgba(254, 254, 255, 0.9);
        box-shadow: 0 8px 25px rgba(31, 78, 121, 0.06);
        transform: translateY(-2px);
    }}
    
    /* Section headers with light professional background */
    .section-header {{
        background: linear-gradient(135deg, rgba(31, 78, 121, 0.9) 0%, rgba(45, 90, 160, 0.9) 100%);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 12px 18px;
        border-radius: 12px;
        margin-bottom: 15px;
        border-left: 4px solid #ffd700;
        box-shadow: 0 3px 12px rgba(31, 78, 121, 0.2);
    }}
    
    .section-header h1, .section-header h2, .section-header h3 {{
        color: #ffffff !important;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
        margin: 0 !important;
        font-weight: 600;
    }}
    
    /* Dashboard controls sidebar with barely visible tint */
    .dashboard-controls {{
        background: rgba(249, 250, 251, 0.8);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 15px;
        padding: 20px;
        border: 1px solid rgba(31, 78, 121, 0.06);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.03);
    }}
    
    /* News articles and content boxes with minimal background */
    .news-article, .content-box {{
        background: rgba(253, 254, 255, 0.75);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 18px;
        margin: 12px 0;
        border: 1px solid rgba(31, 78, 121, 0.08);
        box-shadow: 0 5px 18px rgba(0, 0, 0, 0.03);
        transition: all 0.3s ease;
        color: #4b5563;
    }}
    
    .news-article:hover, .content-box:hover {{
        background: rgba(255, 255, 255, 0.85);
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(31, 78, 121, 0.06);
        border-color: rgba(31, 78, 121, 0.15);
    }}
    
    /* Alert and sentiment analysis boxes with very light tint */
    .sentiment-alert {{
        background: rgba(254, 248, 248, 0.85);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        border: 1px solid rgba(239, 68, 68, 0.15);
        border-left: 4px solid #ef4444;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.04);
    }}
    
    .sentiment-alert h4, .sentiment-alert p {{
        color: #dc2626 !important;
        text-shadow: none;
        font-weight: 600;
    }}
    
    /* Data information panels with ultra-subtle blue tint */
    .data-info-panel {{
        background: rgba(248, 250, 255, 0.8);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 15px;
        padding: 20px;
        margin: 15px 0;
        border: 1px solid rgba(59, 130, 246, 0.1);
        border-left: 4px solid #3b82f6;
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.03);
    }}
    
    .data-info-panel h1, .data-info-panel h2, .data-info-panel h3,
    .data-info-panel h4, .data-info-panel h5, .data-info-panel h6,
    .data-info-panel p, .data-info-panel div {{
        color: #1e40af !important;
    }}
    
    /* List items and text content */
    .stMarkdown li, .stMarkdown ul, .stMarkdown ol {{
        color: #6b7280 !important;
        text-shadow: none;
    }}
    
    /* Specific Streamlit component enhancements with minimal background */
    .stSelectbox, .stMultiSelect, .stTextInput, .stDateInput {{
        background: rgba(252, 253, 254, 0.75) !important;
        border-radius: 8px;
        padding: 5px;
        border: 1px solid rgba(31, 78, 121, 0.08);
    }}
    
    /* Tab content areas with ultra-light background */
    .stTabs [data-baseweb="tab-panel"] {{
        background: rgba(253, 254, 255, 0.8);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 20px;
        margin-top: 10px;
        border: 1px solid rgba(31, 78, 121, 0.06);
        box-shadow: 0 5px 18px rgba(0, 0, 0, 0.02);
        color: #4b5563;
    }}
    
    /* Enhanced interactive feedback */
    .interactive-element {{
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
    }}
    
    .interactive-element:hover {{
        transform: translateY(-1px);
        box-shadow: 0 10px 30px rgba(31, 78, 121, 0.08);
    }}
    
    /* Professional link styling */
    .stMarkdown a {{
        color: #1f4e79 !important;
        text-decoration: none;
        font-weight: 600;
        transition: color 0.3s ease;
    }}
    
    .stMarkdown a:hover {{
        color: #2d5aa0 !important;
        text-decoration: underline;
    }}
    
    /* Better form control visibility */
    .stSelectbox label, .stMultiSelect label, .stTextInput label, .stDateInput label {{
        color: #1f4e79 !important;
        font-weight: 600;
    }}
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def load_comprehensive_pdrm_data():
    """Load comprehensive PDRM social media data"""
    try:
        # Load main dataset
        data = pd.read_csv("data/pdrm_social_data.csv")

        # Load metadata with error handling
        try:
            with open(
                "data/pdrm_social_data_metadata.json", "r", encoding="utf-8"
            ) as f:
                metadata = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load metadata file: {e}")
            # Generate basic metadata from data
            metadata = {
                "generated_at": datetime.now().isoformat(),
                "total_posts": len(data),
                "platforms": (
                    list(data["platform"].unique())
                    if "platform" in data.columns
                    else []
                ),
                "data_quality": {
                    "completeness": 95.0,
                    "unique_users": (
                        len(data["username"].unique())
                        if "username" in data.columns
                        else 0
                    ),
                },
            }

        return data, metadata
    except FileNotFoundError:
        return None, None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None, None


@st.cache_data
def generate_comprehensive_dataset():
    """Generate large realistic PDRM dataset (10,000 posts over 2 months)"""
    try:
        generator = ComprehensivePDRMDataGenerator()
        df = generator.generate_comprehensive_dataset(num_posts=10000, days_back=60)
        data_file, metadata_file = generator.save_dataset_with_metadata(df)
        return df, data_file, metadata_file
    except Exception as e:
        st.error(f"Error generating dataset: {str(e)}")
        return None, None, None


# Initialize comprehensive session state
if "social_data" not in st.session_state:
    # Try to load existing dataset first
    print("🔍 Checking for existing dataset...")
    data, metadata = load_comprehensive_pdrm_data()

    if data is not None:
        print(f"SUCCESS: Found existing dataset with {len(data):,} posts")
        print(
            f"   📂 Categories: {list(data['category'].unique()) if 'category' in data.columns else 'N/A'}"
        )
        print(
            f"   🗓️ Date range: {metadata.get('date_range', {}).get('start', 'N/A')[:10]} to {metadata.get('date_range', {}).get('end', 'N/A')[:10]}"
        )
    else:
        # Generate new dataset if not found
        print("❌ No existing dataset found. Generating new dataset...")
        st.info(
            "📊 No existing dataset found. Generating large realistic PDRM dataset (10,000 posts over 2 months)..."
        )
        data, data_file, metadata_file = generate_comprehensive_dataset()
        if data is not None and metadata_file:
            with open(metadata_file, "r", encoding="utf-8") as f:
                metadata = json.load(f)

    st.session_state.social_data = data
    st.session_state.data_metadata = metadata
    st.session_state.data_loaded = data is not None

# Initialize pre-trained ML models and auto-load
if "pretrained_ml" not in st.session_state:
    st.session_state.pretrained_ml = get_pretrained_models()
    st.session_state.models_ready = False
    st.session_state.ml_performance_data = (
        st.session_state.pretrained_ml.get_performance_data()
    )

# Auto-load models and apply predictions immediately
if st.session_state.data_loaded and not st.session_state.models_ready:
    print("AI: Checking for existing ML models...")

    # Try to load existing models first
    if st.session_state.pretrained_ml.load_pretrained_models():
        print("SUCCESS: Found and loaded existing ML models")
        st.session_state.models_ready = True

        # Apply predictions to existing data if not already present
        if (
            "sentiment" not in st.session_state.social_data.columns
            or "category" not in st.session_state.social_data.columns
        ):
            print("LOADING: Applying ML predictions to dataset...")
            texts = st.session_state.social_data["content"].tolist()
            sentiments, categories = (
                st.session_state.pretrained_ml.predict_sentiment_and_content(texts)
            )
            st.session_state.social_data["sentiment"] = sentiments
            st.session_state.social_data["category"] = categories
            print("SUCCESS: ML predictions applied to dataset")
        else:
            print("SUCCESS: Dataset already has ML predictions")
    else:
        print("❌ No existing ML models found")
        print("💡 Models will need to be trained using the 'Train ML Models' button")
        # Don't auto-train, let user decide when to train

if "news_data" not in st.session_state:
    st.session_state.news_data = None
    st.session_state.news_loaded = False


def main():
    # Header
    st.markdown(
        """
    <div class="main-header">
        <img src="data:image/png;base64,{logo_base64}" alt="PDRM Logo">
        <div class="header-text">
            <h1>PDRM Social Media Analytics Dashboard</h1>
            <p>Royal Malaysia Police - Comprehensive Social Media Monitoring & Analysis System</p>
        </div>
    </div>
    """.format(
            logo_base64=get_logo_base64()
        ),
        unsafe_allow_html=True,
    )

    # Create four tabs
    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📱 Social Media Analytics",
            "📰 News Analytics",
            "🤖 ML Models Performance",
            "📄 AI Report Generation",
        ]
    )

    with tab1:
        render_social_media_dashboard()

    with tab2:
        render_news_analytics_dashboard()

    with tab3:
        render_ml_models_performance_dashboard()

    with tab4:
        render_ai_report_generation_dashboard()


def _get_safe_date_range(data):
    """Safely extract date range from data with proper datetime handling."""
    try:
        if "timestamp" in data.columns and len(data) > 0:
            timestamps = data["timestamp"]

            # Convert to datetime if they're strings
            if isinstance(timestamps.iloc[0], str):
                timestamps = pd.to_datetime(timestamps, errors="coerce")

            # Filter out any NaT values
            valid_timestamps = timestamps.dropna()

            if len(valid_timestamps) > 0:
                return {
                    "start": valid_timestamps.min().strftime("%Y-%m-%d"),
                    "end": valid_timestamps.max().strftime("%Y-%m-%d"),
                }

        return {"start": "N/A", "end": "N/A"}
    except Exception as e:
        st.error(f"Error extracting date range: {str(e)}")
        return {"start": "N/A", "end": "N/A"}


def render_social_media_dashboard():
    """Render comprehensive social media analytics dashboard"""

    # Sidebar
    st.sidebar.title("🔧 Dashboard Controls")

    # System Status Section
    st.sidebar.header("🔋 System Status")

    if st.session_state.data_loaded:
        dataset_status = (
            "✅ Loaded" if st.session_state.data_loaded else "❌ Not Loaded"
        )
        model_status = "✅ Ready" if st.session_state.models_ready else "⚠️ Not Ready"

        st.sidebar.success(f"**Dataset:** {dataset_status}")
        if st.session_state.models_ready:
            st.sidebar.success(f"**ML Models:** {model_status}")
        else:
            st.sidebar.warning(f"**ML Models:** {model_status}")
            st.sidebar.info(
                "💡 Use 'Train ML Models' button below to enable ML features"
            )
    else:
        st.sidebar.error("**System:** Not Ready - No dataset found")

    # Data Information Section
    st.sidebar.header("📊 Dataset Information")

    if st.session_state.data_loaded and st.session_state.data_metadata:
        metadata = st.session_state.data_metadata
        st.sidebar.info(
            f"""
        **Dataset Statistics:**
        - **Total Posts:** {metadata['total_posts']:,}
        - **States Covered:** {metadata['total_states']}
        - **Date Range:** {metadata['date_range']['start'][:10]} to {metadata['date_range']['end'][:10]}
        - **Platforms:** {len(metadata['platforms'])}
        - **Generated:** {metadata['generated_at'][:16]}
        """
        )

        # Show comprehensive data quality metrics
        if "data_quality" in metadata:
            quality = metadata["data_quality"]
            st.sidebar.success(
                f"""
            **Data Quality:**
            - **Completeness:** {quality['completeness']:.1f}%
            - **Unique Users:** {quality['unique_users']:,}
            - **Avg Post Length:** {quality['avg_post_length']:.0f} chars
            """
            )

    # ML Models Status Section
    st.sidebar.header("🤖 ML Models Status")

    if st.session_state.data_loaded:
        if st.session_state.models_ready:
            st.sidebar.success("✅ ML Models Ready!")

            # Show performance summary
            if st.session_state.ml_performance_data:
                training_summary = st.session_state.ml_performance_data.get(
                    "training_summary", {}
                )

                sentiment_f1 = training_summary.get("sentiment_analysis", {}).get(
                    "best_f1", 0
                )
                content_f1 = training_summary.get("content_classification", {}).get(
                    "best_f1", 0
                )

                st.sidebar.info(
                    f"""
                **Model Performance:**
                - **Sentiment F1:** {sentiment_f1:.3f}
                - **Content F1:** {content_f1:.3f}
                """
                )

            # Option to retrain models
            if st.sidebar.button("🔄 Retrain ML Models", type="secondary"):
                train_pretrained_models()
        else:
            st.sidebar.warning("⚠️ ML Models Not Available")
            st.sidebar.info(
                "Train models to enable sentiment analysis and content classification features."
            )
            # Manual train option if auto-loading fails
            if st.sidebar.button("🚀 Train ML Models", type="primary"):
                train_pretrained_models()

    # Advanced Options Section
    st.sidebar.header("⚙️ Advanced Options")
    st.sidebar.info(
        "💡 Use these options only if you want to create fresh data or retrain models"
    )

    # Dataset regeneration option
    if st.sidebar.button(
        "🔄 Generate New Dataset",
        type="secondary",
        help="This will replace the current dataset with a new 10,000-post dataset",
    ):
        with st.spinner(
            "Generating new realistic PDRM dataset (10,000 posts over 2 months)..."
        ):
            try:
                # Clear cache and regenerate
                st.cache_data.clear()
                data, data_file, metadata_file = generate_comprehensive_dataset()
                if data is not None and metadata_file:
                    with open(metadata_file, "r", encoding="utf-8") as f:
                        metadata = json.load(f)

                    st.session_state.social_data = data
                    st.session_state.data_metadata = metadata
                    st.session_state.models_ready = False
                    # Clear ML performance data to trigger reload
                    st.session_state.ml_performance_data = (
                        st.session_state.pretrained_ml.get_performance_data()
                    )
                    st.success("✅ New dataset generated successfully!")
                    st.rerun()
            except Exception as e:
                st.error(f"Error generating new dataset: {str(e)}")

    # Enhanced filtering options
    if st.session_state.data_loaded:
        st.sidebar.header("📊 Data Filters")

        # Date range filter
        min_date = (
            pd.to_datetime(st.session_state.social_data["timestamp"]).min().date()
        )
        max_date = (
            pd.to_datetime(st.session_state.social_data["timestamp"]).max().date()
        )

        date_range = st.sidebar.date_input(
            "📅 Date Range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
        )

        # Platform filter
        platforms = st.session_state.social_data["platform"].unique()
        selected_platforms = st.sidebar.multiselect(
            "📱 Platforms", platforms, default=platforms
        )

        # State filter (new comprehensive feature)
        if "state" in st.session_state.social_data.columns:
            states = sorted(st.session_state.social_data["state"].unique())
            selected_states = st.sidebar.multiselect(
                "🗺️ Malaysian States",
                states,
                default=(
                    states[:5] if len(states) > 5 else states
                ),  # Default to first 5 for performance
            )
        else:
            selected_states = []

        # Sentiment filter (if models are ready)
        if (
            st.session_state.models_ready
            and "sentiment" in st.session_state.social_data.columns
        ):
            sentiments = st.session_state.social_data["sentiment"].unique()
            selected_sentiments = st.sidebar.multiselect(
                "💭 Sentiment", sentiments, default=sentiments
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
                (pd.to_datetime(filtered_data["timestamp"]).dt.date >= date_range[0])
                & (pd.to_datetime(filtered_data["timestamp"]).dt.date <= date_range[1])
            ]

        # Platform filter
        if selected_platforms and len(selected_platforms) > 0:
            filtered_data = filtered_data[
                filtered_data["platform"].isin(selected_platforms)
            ]

        # State filter
        if (
            selected_states
            and len(selected_states) > 0
            and "state" in filtered_data.columns
        ):
            filtered_data = filtered_data[filtered_data["state"].isin(selected_states)]

        # Sentiment filter
        if (
            selected_sentiments
            and len(selected_sentiments) > 0
            and "sentiment" in filtered_data.columns
        ):
            filtered_data = filtered_data[
                filtered_data["sentiment"].isin(selected_sentiments)
            ]

        # Show filter results
        st.sidebar.info(f"**Filtered Results:** {len(filtered_data):,} posts")

    else:
        filtered_data = None

    # Main Dashboard Content
    if not st.session_state.data_loaded:
        st.markdown(
            """
        <div style="text-align: center; padding: 3rem; background: #f8f9fa; border-radius: 10px; margin: 2rem 0;">
            <h3 style="color: #6c757d;">📊 PDRM Social Media Analytics</h3>
            <p style="color: #6c757d; margin: 1rem 0;">No dataset available. Generate a comprehensive PDRM dataset to begin analysis.</p>
            <p style="font-size: 0.9rem; color: #868e96;">The dataset will include realistic social media posts from all Malaysian states with PDRM-focused content.</p>
        </div>
        """,
            unsafe_allow_html=True,
        )
        return

    # Data overview section
    st.markdown("### 📊 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Posts", f"{len(st.session_state.social_data):,}")
    with col2:
        if "state" in st.session_state.social_data.columns:
            st.metric(
                "States Covered", len(st.session_state.social_data["state"].unique())
            )
    with col3:
        st.metric("Platforms", len(st.session_state.social_data["platform"].unique()))
    with col4:
        if "user_type" in st.session_state.social_data.columns:
            st.metric(
                "User Types", len(st.session_state.social_data["user_type"].unique())
            )

    # Always show the full dashboard with ML predictions
    dashboard = DashboardComponents()
    dashboard.render_main_dashboard(filtered_data)

    # Show ML status info if models are not ready
    if not st.session_state.models_ready:
        st.warning(
            "⚠️ **ML Models Not Available** - Some advanced features (sentiment analysis, content classification) are limited. "
            "Use the 'Train ML Models' button in the sidebar to enable full functionality."
        )

    # Export functionality
    st.sidebar.header("📁 Export Data")
    if (
        filtered_data is not None
        and len(filtered_data) > 0
        and isinstance(filtered_data, pd.DataFrame)
    ):
        csv_data = filtered_data.to_csv(index=False)
        st.sidebar.download_button(
            label="📥 Download Filtered Data (CSV)",
            data=csv_data,
            file_name=f"pdrm_social_analytics_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv",
        )


def train_pretrained_models():
    """Train and save ML models for future use"""
    if not st.session_state.data_loaded:
        st.error("No data available for training")
        return

    try:
        # Prepare training data
        texts = st.session_state.social_data["content"].tolist()

        # Train and save models
        success = st.session_state.pretrained_ml.train_and_save_models(texts)

        if success:
            # Apply predictions to dataset
            sentiments, categories = (
                st.session_state.pretrained_ml.predict_sentiment_and_content(texts)
            )

            # Update dataset with predictions
            st.session_state.social_data["sentiment"] = sentiments
            st.session_state.social_data["category"] = categories

            # Update status
            st.session_state.models_ready = True

            # Save updated dataset
            st.session_state.social_data.to_csv(
                "data/pdrm_social_data.csv", index=False
            )

            st.success("✅ ML models trained and saved successfully!")
            st.rerun()

    except Exception as e:
        st.error(f"Error during ML training: {str(e)}")
        st.error("Full error details:")
        st.code(traceback.format_exc())


def render_news_analytics_dashboard():
    """Render news analytics dashboard with automatic data loading"""
    # Always show the news analytics dashboard
    news_analytics = MalaysiaNewsAnalytics()
    news_analytics.render_news_dashboard()


def render_ml_models_performance_dashboard():
    """Render ML models performance comparison dashboard"""
    render_ml_performance_dashboard(st.session_state.ml_performance_data)


def render_ai_report_generation_dashboard():
    """Render AI-powered report generation dashboard with Word document output"""
    st.header("🤖 AI-Powered Report Generation")
    st.markdown(
        "Generate comprehensive Word reports with charts, analysis, and AI recommendations."
    )

    # Check if data is available
    if not st.session_state.get("data_loaded", False):
        st.warning(
            "⚠️ No data loaded. Please ensure the dataset is available to generate reports."
        )
        return

    # Get existing social media data from session state
    data = st.session_state.get("social_data")
    if data is None or len(data) == 0:
        st.error(
            "❌ No social media data available. Please check the Social Media Analytics tab first."
        )
        return

    # Show data summary
    st.success(f"✅ Found {len(data):,} social media posts in the system")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Posts", f"{len(data):,}")
    with col2:
        if "sentiment" in data.columns:
            positive_pct = (data["sentiment"] == "positive").sum() / len(data) * 100
            st.metric("Positive Sentiment", f"{positive_pct:.1f}%")
        else:
            st.metric(
                "Platforms",
                len(data["platform"].unique()) if "platform" in data.columns else "N/A",
            )
    with col3:
        if "state" in data.columns:
            st.metric("States Covered", len(data["state"].unique()))
        else:
            st.metric(
                "Categories",
                len(data["category"].unique()) if "category" in data.columns else "N/A",
            )

    # Get news data - check multiple possible sources
    news_data = None
    possible_news_keys = ["news_articles_data", "news_social_data", "news_data"]

    for key in possible_news_keys:
        temp_news = st.session_state.get(key)
        if temp_news is not None and len(temp_news) > 0:
            news_data = temp_news
            st.success(f"✅ Found {len(news_data):,} news articles in the system")
            break

    if news_data is None or len(news_data) == 0:
        st.info(
            "ℹ️ No news data available. Only social media reports will be generated."
        )
        news_data = pd.DataFrame()

    st.markdown("---")

    # Create two columns for report types
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📱 Social Media Report (Word)")
        st.markdown(
            "Generate a comprehensive Word document with charts, analysis, and AI recommendations."
        )

        # Initialize default configuration
        social_config = {
            "report_title": "PDRM Social Media Analytics Report",
            "executive_summary": True,
            "include_charts": True,
            "chart_types": [
                "Sentiment Distribution",
                "Category Analysis",
                "Time Series Trends",
            ],
            "detailed_analysis": True,
            "statistical_summary": True,
            "ai_recommendations": True,
            "include_references": True,
            "custom_sections": [],
        }

        # Configuration section
        with st.expander("⚙️ Configure Social Media Report", expanded=False):
            try:
                enhanced_generator = get_enhanced_report_generator()
                social_config = enhanced_generator.get_report_configuration(
                    "social_media"
                )
            except Exception as e:
                st.warning(f"Using default configuration: {str(e)}")

        if st.button(
            "📄 Generate Social Media Word Report",
            key="social_word_report",
            type="primary",
            use_container_width=True,
        ):
            with st.spinner(
                "🤖 AI is creating comprehensive Word report with charts..."
            ):
                try:
                    # Get AI recommendations first
                    ai_assistant = get_ai_assistant()
                    report_generator = get_report_generator()
                    enhanced_generator = get_enhanced_report_generator()

                    metadata = {
                        "total_posts": len(data),
                        "date_range": _get_safe_date_range(data),
                    }

                    # Generate AI recommendations (if configured)
                    ai_recommendations = None
                    if social_config.get("ai_recommendations", True):
                        ai_recommendations = (
                            ai_assistant.generate_social_media_recommendations(
                                data, metadata
                            )
                        )

                    # Create comprehensive Word document with configuration
                    doc = enhanced_generator.create_comprehensive_social_media_report(
                        data, metadata, ai_recommendations, social_config
                    )

                    # Save document to bytes
                    doc_bytes = enhanced_generator.save_document_to_bytes(doc)

                    # Display success and download
                    st.success("✅ Word Report Generated Successfully!")
                    st.info(
                        "📊 Your customized report includes selected charts, analysis, and features."
                    )

                    # Download button for Word document
                    st.download_button(
                        label="📥 Download Social Media Report (Word)",
                        data=doc_bytes,
                        file_name=f"PDRM_Social_Media_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True,
                    )

                    # Show preview of AI recommendations
                    with st.expander("🤖 Preview AI Recommendations"):
                        st.markdown(ai_recommendations)

                except Exception as e:
                    st.error(f"❌ Error generating social media Word report: {str(e)}")
                    st.error("Please check that all required libraries are installed.")

    with col2:
        st.subheader("📰 News Analytics Report (Word)")
        st.markdown(
            "Generate Word document with news analysis, charts, and reference links."
        )

        # Show data availability status
        if len(news_data) > 0:
            st.info(f"📰 {len(news_data)} news articles available for analysis")

            # Configuration section for news report
            with st.expander("⚙️ Configure News Analytics Report", expanded=False):
                try:
                    enhanced_generator = get_enhanced_report_generator()
                    news_config = enhanced_generator.get_report_configuration("news")
                except Exception as e:
                    st.warning(f"Using default configuration: {str(e)}")
                    news_config = {
                        "report_title": "PDRM News Analytics Report",
                        "executive_summary": True,
                        "include_charts": True,
                        "chart_types": [
                            "News Sources Distribution",
                            "Topic Analysis",
                            "Publication Timeline",
                        ],
                        "detailed_analysis": True,
                        "ai_recommendations": True,
                        "include_references": True,
                        "custom_sections": [],
                    }

            if st.button(
                "📄 Generate News Analytics Word Report",
                key="news_word_report",
                type="primary",
                use_container_width=True,
            ):
                with st.spinner(
                    "🤖 AI is creating comprehensive news analysis Word report..."
                ):
                    try:
                        # Get AI recommendations first
                        ai_assistant = get_ai_assistant()
                        enhanced_generator = get_enhanced_report_generator()

                        # Generate AI recommendations for news
                        ai_recommendations = (
                            ai_assistant.generate_news_analytics_recommendations(
                                data, news_data
                            )
                        )

                        # Create comprehensive Word document
                        doc = enhanced_generator.create_news_analytics_report(
                            data, news_data, ai_recommendations
                        )

                        # Save document to bytes
                        doc_bytes = enhanced_generator.save_document_to_bytes(doc)

                        # Display success and download
                        st.success(
                            "✅ News Analytics Word Report Generated Successfully!"
                        )
                        st.info(
                            "📄 Your report includes news analysis, reference links, and AI recommendations."
                        )

                        # Download button for Word document
                        st.download_button(
                            label="📥 Download News Analytics Report (Word)",
                            data=doc_bytes,
                            file_name=f"PDRM_News_Analytics_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx",
                            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                            use_container_width=True,
                        )

                        # Show preview of AI recommendations
                        with st.expander("🤖 Preview AI Recommendations"):
                            st.markdown(ai_recommendations)

                    except Exception as e:
                        st.error(
                            f"❌ Error generating news analytics Word report: {str(e)}"
                        )
        else:
            st.info(
                "ℹ️ No news data available. News analytics report requires scraped news data."
            )
            st.markdown("**📝 How to get news data:**")
            st.markdown("1. Go to the **📰 News Analytics** tab")
            st.markdown("2. The system will automatically scrape recent Malaysian news")
            st.markdown("3. Return here to generate news analytics reports")

    # Combined comprehensive report
    st.markdown("---")
    st.subheader("📋 Complete PDRM Analytics Report (Word)")
    st.markdown(
        "Generate a comprehensive Word document combining social media and news analytics with full charts and references."
    )

    # Show combined data status
    st.info(
        f"📊 **Available Data:** {len(data):,} social media posts"
        + (
            f" + {len(news_data):,} news articles"
            if len(news_data) > 0
            else " (No news data)"
        )
    )

    # Configuration section for comprehensive report
    with st.expander("⚙️ Configure Complete PDRM Analytics Report", expanded=False):
        try:
            enhanced_generator = get_enhanced_report_generator()
            comprehensive_config = enhanced_generator.get_report_configuration(
                "comprehensive"
            )
        except Exception as e:
            st.warning(f"Using default configuration: {str(e)}")
            comprehensive_config = {
                "report_title": "PDRM Complete Analytics Report",
                "executive_summary": True,
                "include_charts": True,
                "chart_types": [
                    "Sentiment Distribution",
                    "Category Analysis",
                    "Time Series Trends",
                    "News Sources Distribution",
                    "Topic Analysis",
                    "Publication Timeline",
                ],
                "detailed_analysis": True,
                "ai_recommendations": True,
                "include_references": True,
                "custom_sections": [],
            }

    if st.button(
        "📄 Generate Complete Word Report",
        key="comprehensive_word_report",
        type="secondary",
        use_container_width=True,
    ):
        with st.spinner("🤖 AI is generating complete comprehensive Word report..."):
            try:
                # Get AI assistant and generators
                ai_assistant = get_ai_assistant()
                enhanced_generator = get_enhanced_report_generator()

                metadata = {
                    "total_posts": len(data),
                    "date_range": _get_safe_date_range(data),
                }

                # Generate AI recommendations for both
                social_recommendations = (
                    ai_assistant.generate_social_media_recommendations(data, metadata)
                )

                # Start with social media report
                doc = enhanced_generator.create_comprehensive_social_media_report(
                    data, metadata, social_recommendations, comprehensive_config
                )

                # Add news section if available
                if len(news_data) > 0:
                    news_recommendations = (
                        ai_assistant.generate_news_analytics_recommendations(
                            data, news_data
                        )
                    )

                    # Add page break and news section
                    doc.add_page_break()
                    doc.add_paragraph("NEWS ANALYTICS SECTION", style="PDRM Header")

                    # Add news metrics
                    doc.add_paragraph("NEWS COVERAGE ANALYSIS", style="PDRM Subheader")

                    news_table = doc.add_table(rows=1, cols=2)
                    news_table.style = "Table Grid"
                    hdr_cells = news_table.rows[0].cells
                    hdr_cells[0].text = "News Metric"
                    hdr_cells[1].text = "Value"

                    news_metrics = [
                        ("Total Articles", str(len(news_data))),
                        (
                            "Date Range",
                            f"{news_data['published_date'].min()[:10] if 'published_date' in news_data.columns else 'N/A'} to {news_data['published_date'].max()[:10] if 'published_date' in news_data.columns else 'N/A'}",
                        ),
                    ]

                    for metric, value in news_metrics:
                        row_cells = news_table.add_row().cells
                        row_cells[0].text = metric
                        row_cells[1].text = value

                    # Add news analytics charts if configured
                    if comprehensive_config.get("include_charts", True):
                        doc.add_paragraph()
                        doc.add_paragraph(
                            "NEWS ANALYTICS VISUALIZATIONS", style="PDRM Subheader"
                        )

                        # Create news charts based on configuration
                        news_chart_types = [
                            chart
                            for chart in comprehensive_config.get("chart_types", [])
                            if chart
                            in [
                                "News Sources Distribution",
                                "Topic Analysis",
                                "Publication Timeline",
                                "Sentiment Trends",
                                "Geographic Coverage",
                            ]
                        ]

                        if not news_chart_types:
                            # Default news charts if none specified
                            news_chart_types = [
                                "News Sources Distribution",
                                "Topic Analysis",
                                "Publication Timeline",
                            ]

                        try:
                            news_charts = enhanced_generator.create_filtered_news_analytics_charts(
                                news_data, news_chart_types
                            )

                            for fig, chart_title in news_charts:
                                if fig:
                                    enhanced_generator.add_chart_to_doc(
                                        doc, fig, chart_title
                                    )
                                    doc.add_paragraph()

                            if not news_charts:
                                doc.add_paragraph(
                                    "Note: News charts could not be generated due to insufficient data."
                                )

                        except Exception as e:
                            doc.add_paragraph(
                                f"Note: News charts could not be generated: {str(e)}"
                            )

                    # Add AI recommendations for news
                    doc.add_paragraph()
                    if comprehensive_config.get("ai_recommendations", True):
                        doc.add_paragraph(
                            "AI-POWERED NEWS STRATEGY RECOMMENDATIONS",
                            style="PDRM Subheader",
                        )
                        doc.add_paragraph(news_recommendations)

                    # Add reference links if configured
                    if (
                        comprehensive_config.get("include_references", True)
                        and "url" in news_data.columns
                    ):
                        doc.add_paragraph()
                        doc.add_paragraph(
                            "REFERENCE NEWS LINKS", style="PDRM Subheader"
                        )
                        doc.add_paragraph("The following news articles were analyzed:")

                        for idx, (_, article) in enumerate(news_data.iterrows(), 1):
                            if article.get("url"):
                                link_text = f"{idx}. {article.get('title', 'Untitled')}\n   URL: {article.get('url', 'N/A')}\n   Date: {article.get('published_date', 'N/A')[:10] if article.get('published_date') else 'N/A'}"
                                doc.add_paragraph(link_text)

                # Save document to bytes
                doc_bytes = enhanced_generator.save_document_to_bytes(doc)

                # Display success and download
                st.success(
                    "✅ Complete PDRM Analytics Word Report Generated Successfully!"
                )
                st.info(
                    "� Your comprehensive report includes social media analysis, news analytics, charts, AI recommendations, and reference links."
                )

                # Download button for complete Word document
                st.download_button(
                    label="📥 Download Complete PDRM Report (Word)",
                    data=doc_bytes,
                    file_name=f"PDRM_Complete_Analytics_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx",
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                    use_container_width=True,
                )

            except Exception as e:
                st.error(f"❌ Error generating comprehensive Word report: {str(e)}")
                st.exception(e)

    # Additional information
    st.markdown("---")
    st.markdown("### ℹ️ About Enhanced Word Report Generation")
    st.info(
        """
    **New Features in Word Reports:**
    - 📄 Professional Word document format (.docx) for easy editing
    - 📊 Embedded charts and visualizations
    - 🤖 AI-powered analysis and strategic recommendations
    - � Comprehensive social media sentiment analysis
    - 📰 News analytics with reference links
    - 🎯 Actionable insights for PDRM leadership
    - � Statistical tables and metrics
    - � Full news article references with URLs
    - � Executive summary and detailed analysis sections
    
    **Report Contents:**
    - Executive Summary
    - Key Performance Indicators
    - Data Visualizations (Charts embedded as images)
    - Detailed Analysis by Category
    - AI Strategic Recommendations  
    - Sample Posts Analysis
    - Reference Links (for news reports)
    - Professional PDRM formatting
    
    **Note:** Word reports can be opened in Microsoft Word, Google Docs, or any compatible editor for further customization.
    """
    )


if __name__ == "__main__":
    main()
