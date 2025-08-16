#!/usr/bin/env python3
"""
Floating Report Generation Button Component
Creates professional reports with AI recommendations
"""

import streamlit as st
import pandas as pd
import plotly.io as pio
from datetime import datetime
import base64
from io import BytesIO
import json
import os


def create_floating_report_button():
    """Create floating button for report generation"""

    # Add custom CSS for floating button
    st.markdown(
        """
    <style>
    .floating-button {
        position: fixed;
        bottom: 20px;
        right: 20px;
        z-index: 999;
        background: linear-gradient(45deg, #1f4e79, #2d5aa0);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 15px 25px;
        font-size: 16px;
        font-weight: bold;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
        transition: all 0.3s ease;
    }
    
    .floating-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.4);
        background: linear-gradient(45deg, #2d5aa0, #1f4e79);
    }
    
    .report-modal {
        position: fixed;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        background: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        z-index: 1000;
        max-width: 600px;
        width: 90%;
        max-height: 80vh;
        overflow-y: auto;
    }
    
    .report-backdrop {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.5);
        z-index: 999;
    }
    </style>
    
    <div id="floating-report-btn" class="floating-button" onclick="openReportModal()">
        📊 Generate AI Report
    </div>
    
    <script>
    function openReportModal() {
        // This will be handled by Streamlit session state
        window.parent.postMessage({type: 'open_report_modal'}, '*');
    }
    </script>
    """,
        unsafe_allow_html=True,
    )


def show_report_generation_modal():
    """Show the report generation configuration modal"""

    st.markdown("### 🤖 AI-Powered Report Generation")
    st.markdown(
        "Generate comprehensive analytics reports with AI-powered insights and recommendations."
    )

    # Report type selection
    report_type = st.radio(
        "📊 Select Report Type:",
        ["📱 Social Media Analytics", "📰 News Analytics", "📋 Combined Report"],
        help="Choose the type of analytics report to generate",
    )

    # Report configuration
    st.markdown("#### ⚙️ Report Configuration")

    col1, col2 = st.columns(2)

    with col1:
        include_charts = st.checkbox(
            "📈 Include Charts",
            value=True,
            help="Include interactive charts in the report",
        )
        include_recommendations = st.checkbox(
            "💡 AI Recommendations",
            value=True,
            help="Include AI-powered strategic recommendations",
        )

    with col2:
        include_raw_data = st.checkbox(
            "📊 Include Raw Data", value=False, help="Include detailed data tables"
        )
        include_methodology = st.checkbox(
            "🔬 Include Methodology",
            value=True,
            help="Include analysis methodology section",
        )

    # Report details
    st.markdown("#### 📝 Report Details")

    report_title = st.text_input(
        "Report Title:",
        value=f"PDRM Analytics Report - {datetime.now().strftime('%B %Y')}",
        help="Custom title for your report",
    )

    report_purpose = st.selectbox(
        "Report Purpose:",
        [
            "📊 Monthly Review",
            "🚨 Crisis Analysis",
            "📈 Performance Assessment",
            "🎯 Strategic Planning",
            "📋 Executive Summary",
        ],
        help="Select the primary purpose of this report",
    )

    recipient = st.selectbox(
        "Target Audience:",
        [
            "👔 Executive Leadership",
            "👮 Operational Teams",
            "📢 Public Relations",
            "📊 Analytics Team",
            "🏛️ Government Officials",
        ],
        help="Who will be reading this report?",
    )

    # Advanced options
    with st.expander("⚙️ Advanced Options"):
        time_period = st.selectbox(
            "Analysis Period:",
            [
                "📅 Last 7 Days",
                "📅 Last 30 Days",
                "📅 Last 3 Months",
                "📅 Custom Period",
            ],
            index=1,
        )

        if time_period == "📅 Custom Period":
            col1, col2 = st.columns(2)
            with col1:
                start_date = st.date_input("Start Date:")
            with col2:
                end_date = st.date_input("End Date:")

        priority_focus = st.multiselect(
            "Priority Focus Areas:",
            [
                "🚦 Traffic Management",
                "🏘️ Community Relations",
                "📱 Social Media Strategy",
                "📰 Media Relations",
                "🚨 Crisis Communication",
            ],
            default=["🚦 Traffic Management", "🏘️ Community Relations"],
        )

        detail_level = st.slider(
            "Report Detail Level:",
            1,
            5,
            3,
            help="1=Executive Summary, 5=Comprehensive Analysis",
        )

    # Generation buttons
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 1])

    with col1:
        if st.button("📄 Generate Report", type="primary", use_container_width=True):
            return generate_report(
                report_type,
                {
                    "title": report_title,
                    "purpose": report_purpose,
                    "recipient": recipient,
                    "include_charts": include_charts,
                    "include_recommendations": include_recommendations,
                    "include_raw_data": include_raw_data,
                    "include_methodology": include_methodology,
                    "priority_focus": priority_focus,
                    "detail_level": detail_level,
                },
            )

    with col2:
        if st.button("👁️ Preview", type="secondary", use_container_width=True):
            return preview_report(report_type)

    with col3:
        if st.button("❌ Cancel", use_container_width=True):
            st.session_state.show_report_modal = False
            st.rerun()

    return None


def generate_report(report_type: str, config: dict):
    """Generate the actual report based on configuration"""
    try:
        from src.ai_assistant import get_report_generator

        generator = get_report_generator()

        # Get data from session state
        if not st.session_state.data_loaded:
            st.error("❌ No data available for report generation")
            return None

        data = st.session_state.social_data
        metadata = st.session_state.data_metadata

        # Generate report based on type
        if report_type == "📱 Social Media Analytics":
            report_content = generator.generate_social_media_report(data, metadata)
            filename = f"PDRM_Social_Media_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

        elif report_type == "📰 News Analytics":
            news_data = getattr(st.session_state, "news_data", pd.DataFrame())
            report_content = generator.generate_news_analytics_report(data, news_data)
            filename = f"PDRM_News_Analytics_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

        elif report_type == "📋 Combined Report":
            # Generate combined report
            social_report = generator.generate_social_media_report(data, metadata)
            news_data = getattr(st.session_state, "news_data", pd.DataFrame())
            news_report = generator.generate_news_analytics_report(data, news_data)

            report_content = f"""
# COMPREHENSIVE PDRM ANALYTICS REPORT
**Generated:** {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
**Report Type:** Combined Social Media & News Analytics

---

{social_report}

---

{news_report}

---

## INTEGRATED RECOMMENDATIONS

### Cross-Platform Strategy
1. **Unified Messaging:** Ensure consistency between social media response and news communication
2. **Rapid Response:** Coordinate social media and news response for maximum effectiveness
3. **Proactive Engagement:** Use social media insights to inform news media strategy

### Strategic Integration
- **Social Media Trends** inform **News Response Strategy**
- **News Coverage Analysis** guides **Social Media Content Planning**
- **Combined Intelligence** enables **Comprehensive Public Relations Management**

---
*This integrated report provides holistic view of PDRM's public perception across all digital channels.*
            """
            filename = f"PDRM_Comprehensive_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

        # Create download link
        b64_report = base64.b64encode(report_content.encode()).decode()
        href = f'<a href="data:text/markdown;base64,{b64_report}" download="{filename}" style="text-decoration: none;">'

        # Show success message with download
        st.success("✅ Report generated successfully!")
        st.markdown(
            f"""
        <div style="text-align: center; padding: 20px; background: #e8f5e8; border-radius: 10px; margin: 20px 0;">
            <h3 style="color: #2d5aa0;">📄 {config['title']}</h3>
            <p style="color: #666;">Report generated with AI-powered insights and recommendations</p>
            {href}<button style="background: #1f4e79; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; font-size: 16px;">
                📥 Download Report
            </button></a>
        </div>
        """,
            unsafe_allow_html=True,
        )

        # Show report preview
        with st.expander("👁️ Preview Generated Report"):
            st.markdown(
                report_content[:2000] + "..."
                if len(report_content) > 2000
                else report_content
            )

        # Store in session state for potential sharing
        st.session_state.last_generated_report = {
            "content": report_content,
            "filename": filename,
            "config": config,
            "generated_at": datetime.now().isoformat(),
        }

        return report_content

    except Exception as e:
        st.error(f"❌ Error generating report: {str(e)}")
        return None


def preview_report(report_type: str):
    """Show a preview of what the report will contain"""

    preview_content = {
        "📱 Social Media Analytics": """
        ## Report Preview - Social Media Analytics
        
        **Sections Included:**
        1. 📊 Executive Summary
        2. 💭 Sentiment Analysis 
        3. 🏷️ Content Category Breakdown
        4. 🗺️ Geographic Distribution
        5. 📈 Engagement Analysis
        6. 🤖 AI-Powered Recommendations
        7. 📊 Methodology & Data Quality
        
        **Key Features:**
        - Professional government-style formatting
        - Interactive charts and visualizations
        - AI-generated strategic recommendations
        - Actionable insights for leadership
        """,
        "📰 News Analytics": """
        ## Report Preview - News Analytics
        
        **Sections Included:**
        1. 📰 News Coverage Summary
        2. 💬 Public Reaction Analysis
        3. 🎯 High-Impact Stories
        4. 📊 Sentiment by News Category
        5. 🤖 Crisis Communication Recommendations
        6. 📈 Media Relations Strategy
        
        **Key Features:**
        - Real Malaysian news analysis
        - Social media reaction tracking
        - Crisis communication insights
        - Media relations recommendations
        """,
        "📋 Combined Report": """
        ## Report Preview - Combined Analytics
        
        **Sections Included:**
        1. 🔄 Integrated Executive Summary
        2. 📱 Social Media Analytics (Full)
        3. 📰 News Analytics (Full)
        4. 🎯 Cross-Platform Insights
        5. 🤝 Unified Strategy Recommendations
        6. 📊 Comprehensive Data Analysis
        
        **Key Features:**
        - Holistic view of PDRM digital presence
        - Cross-platform correlation analysis
        - Integrated strategic recommendations
        - Complete public perception overview
        """,
    }

    st.info("👁️ **Report Preview**")
    st.markdown(preview_content.get(report_type, "Preview not available"))


def render_floating_report_system():
    """Main function to render the floating report system"""

    # Initialize session state
    if "show_report_modal" not in st.session_state:
        st.session_state.show_report_modal = False

    # Create floating button
    create_floating_report_button()

    # Check for button click (simulate with session state)
    if st.sidebar.button("📊 Generate AI Report", help="Open report generation wizard"):
        st.session_state.show_report_modal = True

    # Show modal if requested
    if st.session_state.show_report_modal:
        with st.container():
            st.markdown("---")
            show_report_generation_modal()
