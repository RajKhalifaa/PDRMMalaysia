#!/usr/bin/env python3
"""
Enhanced Word Document Report Generator for PDRM Analytics
Creates comprehensive Word reports with charts, tables, and analysis
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import io
import base64
import os
import tempfile
from typing import Dict, List, Tuple
import numpy as np
from scripts.ai_assistant import get_ai_assistant, get_report_generator


class EnhancedWordReportGenerator:
    def __init__(self):
        self.temp_dir = tempfile.mkdtemp()

    def get_report_configuration(self, report_type="social_media"):
        """Get user configuration for report generation"""
        st.subheader("🎛️ Report Configuration")

        config = {}

        # Basic Information
        with st.expander("📋 Basic Report Information", expanded=True):
            config["report_title"] = st.text_input(
                "Report Title",
                value=f"PDRM {report_type.replace('_', ' ').title()} Analytics Report",
                key=f"{report_type}_report_title",
            )
            config["executive_summary"] = st.checkbox(
                "Include Executive Summary",
                value=True,
                help="Add a high-level overview at the beginning",
                key=f"{report_type}_executive_summary",
            )
            config["date_range_filter"] = st.checkbox(
                "Filter by Date Range",
                value=False,
                help="Include only data within specified date range",
                key=f"{report_type}_date_range_filter",
            )

            if config["date_range_filter"]:
                col1, col2 = st.columns(2)
                with col1:
                    config["start_date"] = st.date_input(
                        "Start Date", key=f"{report_type}_start_date"
                    )
                with col2:
                    config["end_date"] = st.date_input(
                        "End Date", key=f"{report_type}_end_date"
                    )

        # Charts and Visualizations
        with st.expander("📊 Charts & Visualizations", expanded=True):
            config["include_charts"] = st.checkbox(
                "Include Charts", value=True, key=f"{report_type}_include_charts"
            )

            if config["include_charts"]:
                if report_type == "social_media":
                    config["chart_types"] = st.multiselect(
                        "Select Chart Types:",
                        options=[
                            "Sentiment Distribution",
                            "Category Analysis",
                            "Time Series Trends",
                            "Geographic Distribution",
                            "Engagement Metrics",
                            "Platform Activity",
                        ],
                        default=[
                            "Sentiment Distribution",
                            "Category Analysis",
                            "Time Series Trends",
                        ],
                        key=f"{report_type}_chart_types",
                    )
                elif report_type == "news":
                    config["chart_types"] = st.multiselect(
                        "Select Chart Types:",
                        options=[
                            "News Sources Distribution",
                            "Topic Analysis",
                            "Publication Timeline",
                            "Sentiment Trends",
                            "Geographic Coverage",
                        ],
                        default=[
                            "News Sources Distribution",
                            "Topic Analysis",
                            "Publication Timeline",
                        ],
                        key=f"{report_type}_chart_types",
                    )

        # Analysis Sections
        with st.expander("🔍 Analysis Sections", expanded=True):
            config["detailed_analysis"] = st.checkbox(
                "Include Detailed Analysis",
                value=True,
                key=f"{report_type}_detailed_analysis",
            )
            config["statistical_summary"] = st.checkbox(
                "Include Statistical Summary",
                value=True,
                key=f"{report_type}_statistical_summary",
            )
            config["trend_analysis"] = st.checkbox(
                "Include Trend Analysis",
                value=True,
                key=f"{report_type}_trend_analysis",
            )
            config["geographical_analysis"] = st.checkbox(
                "Include Geographic Analysis",
                value=True,
                key=f"{report_type}_geographical_analysis",
            )

        # AI Features
        with st.expander("🤖 AI-Powered Features", expanded=True):
            config["ai_recommendations"] = st.checkbox(
                "Include AI Recommendations",
                value=True,
                key=f"{report_type}_ai_recommendations",
            )
            config["ai_insights"] = st.checkbox(
                "Include AI-Generated Insights",
                value=True,
                key=f"{report_type}_ai_insights",
            )
            config["predictive_analysis"] = st.checkbox(
                "Include Predictive Analysis",
                value=False,
                key=f"{report_type}_predictive_analysis",
            )

        # References and Appendix
        with st.expander("📚 References & Appendix", expanded=True):
            config["include_references"] = st.checkbox(
                "Include Reference Links",
                value=True,
                key=f"{report_type}_include_references",
            )
            config["include_methodology"] = st.checkbox(
                "Include Methodology Section",
                value=False,
                key=f"{report_type}_include_methodology",
            )
            config["include_raw_data_summary"] = st.checkbox(
                "Include Raw Data Summary",
                value=False,
                key=f"{report_type}_include_raw_data_summary",
            )

        # Custom Sections
        with st.expander("➕ Custom Sections", expanded=False):
            config["custom_sections"] = []

            num_custom = st.number_input(
                "Number of Custom Sections",
                min_value=0,
                max_value=5,
                value=0,
                key=f"{report_type}_num_custom",
            )

            for i in range(int(num_custom)):
                st.markdown(f"**Custom Section {i+1}**")
                section_title = st.text_input(
                    f"Section Title {i+1}", key=f"{report_type}_custom_title_{i}"
                )
                section_content = st.text_area(
                    f"Section Content {i+1}", key=f"{report_type}_custom_content_{i}"
                )

                if section_title and section_content:
                    config["custom_sections"].append(
                        {"title": section_title, "content": section_content}
                    )

        return config

    def create_word_document(self):
        """Create a new Word document with PDRM styling"""
        doc = Document()

        # Set document margins
        sections = doc.sections
        for section in sections:
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
            section.left_margin = Inches(1)
            section.right_margin = Inches(1)

        # Add custom styles
        self._add_custom_styles(doc)

        return doc

    def _add_custom_styles(self, doc):
        """Add custom styles to the document"""
        styles = doc.styles

        # Title style
        title_style = styles.add_style("PDRM Title", WD_STYLE_TYPE.PARAGRAPH)
        title_font = title_style.font
        title_font.name = "Arial"
        title_font.size = Pt(18)
        title_font.bold = True
        title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Header style
        header_style = styles.add_style("PDRM Header", WD_STYLE_TYPE.PARAGRAPH)
        header_font = header_style.font
        header_font.name = "Arial"
        header_font.size = Pt(14)
        header_font.bold = True

        # Subheader style
        subheader_style = styles.add_style("PDRM Subheader", WD_STYLE_TYPE.PARAGRAPH)
        subheader_font = subheader_style.font
        subheader_font.name = "Arial"
        subheader_font.size = Pt(12)
        subheader_font.bold = True

    def add_chart_to_doc(self, doc, fig, title):
        """Add a Plotly chart to the Word document with improved formatting and alignment"""
        try:
            # Update figure layout for Word document with enhanced formatting
            fig.update_layout(
                plot_bgcolor="white",
                paper_bgcolor="white",
                font=dict(color="black", family="Arial", size=12),
                title_font_color="black",
                title_font_size=16,
                title_x=0.5,  # Center the title
                legend_font_color="black",
                legend_font_size=11,
                margin=dict(l=80, r=80, t=80, b=80),  # Add proper margins
                showlegend=True,
                legend=dict(
                    orientation="v", yanchor="top", y=1, xanchor="left", x=1.05
                ),
            )

            # Update axes for better visibility and alignment
            if hasattr(fig, "update_xaxes"):
                fig.update_xaxes(
                    gridcolor="lightgray",
                    linecolor="black",
                    tickcolor="black",
                    tickfont=dict(size=10),
                    title_font_size=12,
                    tickangle=(
                        -45
                        if len(
                            str(
                                fig.data[0].x[0]
                                if fig.data
                                and hasattr(fig.data[0], "x")
                                and len(fig.data[0].x) > 0
                                else ""
                            )
                        )
                        > 8
                        else 0
                    ),
                )
            if hasattr(fig, "update_yaxes"):
                fig.update_yaxes(
                    gridcolor="lightgray",
                    linecolor="black",
                    tickcolor="black",
                    tickfont=dict(size=10),
                    title_font_size=12,
                )

            # Special formatting for different chart types
            if fig.data and len(fig.data) > 0:
                chart_type = type(fig.data[0]).__name__

                # Pie chart specific formatting
                if "Pie" in chart_type:
                    fig.update_traces(
                        textposition="inside",
                        textinfo="percent+label",
                        textfont_size=11,
                        pull=[
                            0.05 if i == 0 else 0
                            for i in range(len(fig.data[0].values))
                        ],  # Slightly pull out first slice
                    )
                    fig.update_layout(
                        showlegend=True,
                        legend=dict(
                            orientation="v",
                            yanchor="middle",
                            y=0.5,
                            xanchor="left",
                            x=1.05,
                        ),
                    )

                # Bar chart specific formatting
                elif "Bar" in chart_type:
                    fig.update_traces(
                        texttemplate="%{y}", textposition="outside", textfont_size=10
                    )
                    # Adjust layout for horizontal bars
                    if (
                        hasattr(fig.data[0], "orientation")
                        and fig.data[0].orientation == "h"
                    ):
                        fig.update_layout(height=max(400, len(fig.data[0].y) * 25))

                # Line chart specific formatting
                elif (
                    "Scatter" in chart_type
                    and fig.data[0].mode
                    and "lines" in fig.data[0].mode
                ):
                    fig.update_traces(line=dict(width=3))
                    fig.update_layout(hovermode="x unified")

            # Export chart as high-quality image with larger dimensions for better clarity
            img_bytes = fig.to_image(
                format="png",
                width=1000,  # Increased width
                height=650,  # Increased height
                scale=2,  # Higher resolution
                engine="kaleido",
            )

            # Save to temporary file
            img_path = os.path.join(
                self.temp_dir, f"{title.replace(' ', '_').replace('/', '_')}.png"
            )
            with open(img_path, "wb") as f:
                f.write(img_bytes)

            # Add to document with better formatting
            chart_paragraph = doc.add_paragraph()
            chart_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # Add chart title with proper spacing
            title_paragraph = doc.add_paragraph(title, style="PDRM Subheader")
            title_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # Add the image with optimal size for Word document
            picture_paragraph = doc.add_paragraph()
            picture_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = (
                picture_paragraph.runs[0]
                if picture_paragraph.runs
                else picture_paragraph.add_run()
            )
            run.add_picture(
                img_path, width=Inches(6.5)
            )  # Slightly larger for better visibility

            # Add spacing after chart
            doc.add_paragraph()

            return True
        except Exception as e:
            st.error(f"Error adding chart '{title}': {str(e)}")
            return False

    def create_filtered_social_media_charts(self, data, selected_chart_types):
        """Create only the selected chart types for social media data"""
        charts = []

        # Map chart types to their creation methods
        chart_methods = {
            "Sentiment Distribution": self._create_sentiment_chart,
            "Category Analysis": self._create_category_chart,
            "Time Series Trends": self._create_time_series_chart,
            "Geographic Distribution": self._create_geographic_chart,
            "Engagement Metrics": self._create_engagement_chart,
            "Platform Activity": self._create_platform_chart,
        }

        for chart_type in selected_chart_types:
            if chart_type in chart_methods:
                try:
                    fig, title = chart_methods[chart_type](data)
                    if fig:
                        charts.append((fig, title))
                except Exception as e:
                    st.warning(f"Could not create chart '{chart_type}': {str(e)}")

        return charts

    def create_filtered_news_analytics_charts(self, news_data, selected_chart_types):
        """Create filtered charts for news analytics based on user selection"""
        chart_methods = {
            "News Sources Distribution": self._create_news_sources_chart,
            "Topic Analysis": self._create_news_topic_chart,
            "Publication Timeline": self._create_news_timeline_chart,
            "Sentiment Trends": self._create_news_sentiment_chart,
            "Geographic Coverage": self._create_news_geographic_chart,
        }

        charts = []
        for chart_type in selected_chart_types:
            if chart_type in chart_methods:
                try:
                    fig, title = chart_methods[chart_type](news_data)
                    if fig:
                        charts.append((fig, title))
                except Exception as e:
                    st.warning(f"Could not create {chart_type} chart: {str(e)}")

        return charts

    def _create_news_sources_chart(self, news_data):
        """Create news sources distribution chart"""
        if "source" not in news_data.columns:
            # Extract domain from URL if source not available
            if "url" in news_data.columns:
                news_data = news_data.copy()
                news_data["source"] = news_data["url"].str.extract(
                    r"https?://(?:www\.)?([^/]+)"
                )[0]
            else:
                return None, None

        source_counts = news_data["source"].value_counts().head(10)

        fig = go.Figure(
            data=[
                go.Bar(
                    x=source_counts.values,
                    y=source_counts.index,
                    orientation="h",
                    marker_color="#1f4e79",
                    text=source_counts.values,
                    textposition="inside",
                    textfont=dict(color="white", size=11),
                )
            ]
        )

        fig.update_layout(
            title="News Sources Distribution",
            xaxis_title="Number of Articles",
            yaxis_title="News Source",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
        )

        return fig, "News Sources Distribution"

    def _create_news_topic_chart(self, news_data):
        """Create news topic analysis chart"""
        if "title" not in news_data.columns:
            return None, None

        # Simple topic extraction from titles (you can enhance this)
        topics = []
        keywords = [
            "police",
            "crime",
            "traffic",
            "safety",
            "arrest",
            "investigation",
            "patrol",
            "enforcement",
        ]

        for _, row in news_data.iterrows():
            title = str(row["title"]).lower()
            found_topics = [keyword for keyword in keywords if keyword in title]
            topics.extend(found_topics if found_topics else ["general"])

        topic_counts = pd.Series(topics).value_counts().head(8)

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=[topic.title() for topic in topic_counts.index],
                    values=topic_counts.values,
                    hole=0.3,
                    marker=dict(
                        colors=[
                            "#1f4e79",
                            "#2d5aa0",
                            "#4a6fa5",
                            "#28a745",
                            "#ffc107",
                            "#17a2b8",
                            "#dc3545",
                            "#6c757d",
                        ]
                    ),
                )
            ]
        )

        fig.update_layout(
            title="News Topic Distribution",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
        )

        return fig, "News Topic Distribution"

    def _create_news_timeline_chart(self, news_data):
        """Create news publication timeline chart"""
        if "published_date" not in news_data.columns:
            return None, None

        news_copy = news_data.copy()
        news_copy["date"] = pd.to_datetime(news_copy["published_date"]).dt.date
        daily_counts = news_copy.groupby("date").size()

        fig = go.Figure(
            data=[
                go.Scatter(
                    x=daily_counts.index,
                    y=daily_counts.values,
                    mode="lines+markers",
                    line=dict(color="#1f4e79", width=3),
                    marker=dict(color="#1f4e79", size=8),
                    fill="tozeroy",
                    fillcolor="rgba(31, 78, 121, 0.1)",
                )
            ]
        )

        fig.update_layout(
            title="News Publication Timeline",
            xaxis_title="Date",
            yaxis_title="Number of Articles",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
        )

        return fig, "News Publication Timeline"

    def _create_news_sentiment_chart(self, news_data):
        """Create news sentiment trends chart"""
        if "sentiment" not in news_data.columns:
            return None, None

        sentiment_counts = news_data["sentiment"].value_counts()
        colors = {"positive": "#28a745", "neutral": "#6c757d", "negative": "#dc3545"}

        fig = go.Figure(
            data=[
                go.Bar(
                    x=[s.title() for s in sentiment_counts.index],
                    y=sentiment_counts.values,
                    marker_color=[
                        colors.get(s, "#1f4e79") for s in sentiment_counts.index
                    ],
                    text=sentiment_counts.values,
                    textposition="inside",
                    textfont=dict(color="white", size=12),
                )
            ]
        )

        fig.update_layout(
            title="News Sentiment Distribution",
            xaxis_title="Sentiment",
            yaxis_title="Number of Articles",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
        )

        return fig, "News Sentiment Distribution"

    def _create_news_geographic_chart(self, news_data):
        """Create news geographic coverage chart"""
        # Simple geographic analysis based on content
        locations = []
        states = [
            "kuala lumpur",
            "selangor",
            "johor",
            "penang",
            "perak",
            "sabah",
            "sarawak",
            "kedah",
            "kelantan",
            "terengganu",
        ]

        for _, row in news_data.iterrows():
            content = str(row.get("content", "") + " " + row.get("title", "")).lower()
            found_locations = [state for state in states if state in content]
            locations.extend(found_locations if found_locations else ["general"])

        location_counts = pd.Series(locations).value_counts().head(8)

        fig = go.Figure(
            data=[
                go.Bar(
                    x=[loc.title() for loc in location_counts.index],
                    y=location_counts.values,
                    marker_color="#17a2b8",
                    text=location_counts.values,
                    textposition="inside",
                    textfont=dict(color="white", size=11),
                )
            ]
        )

        fig.update_layout(
            title="Geographic Coverage",
            xaxis_title="Location",
            yaxis_title="Number of Articles",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
            xaxis_tickangle=-45,
        )

        return fig, "Geographic Coverage"

    def _create_sentiment_chart(self, data):
        """Create sentiment distribution chart with improved formatting"""
        if "sentiment" not in data.columns:
            return None, None

        sentiment_counts = data["sentiment"].value_counts()
        colors = {"positive": "#28a745", "neutral": "#6c757d", "negative": "#dc3545"}

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=[s.title() for s in sentiment_counts.index],
                    values=sentiment_counts.values,
                    hole=0.3,
                    marker=dict(
                        colors=[
                            colors.get(s, "#1f4e79") for s in sentiment_counts.index
                        ]
                    ),
                    textinfo="label+percent+value",
                    textfont=dict(color="black", size=12),
                )
            ]
        )

        fig.update_layout(
            title="Sentiment Distribution Analysis",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=400,
        )

        # Enhanced formatting for pie chart
        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            textfont_size=12,
            marker=dict(line=dict(color="white", width=2)),
        )

        fig.update_layout(font_size=12, title_x=0.5, width=800, height=600)

        return fig, "Sentiment Distribution Analysis"

    def _create_category_chart(self, data):
        """Create category analysis chart with improved formatting"""
        if "category" not in data.columns:
            return None, None

        category_counts = data["category"].value_counts().head(10)

        # Format category names
        formatted_categories = [
            cat.replace("_", " ").title() for cat in category_counts.index
        ]

        fig = go.Figure(
            data=[
                go.Bar(
                    x=category_counts.values,
                    y=formatted_categories,
                    orientation="h",
                    marker_color="#1f4e79",
                    text=category_counts.values,
                    textposition="inside",
                    textfont=dict(color="white", size=11),
                )
            ]
        )

        fig.update_layout(
            title="Top 10 Categories by Post Volume",
            xaxis_title="Number of Posts",
            yaxis_title="Category",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=max(400, len(category_counts) * 40),
            yaxis=dict(categoryorder="total ascending"),
        )

        return fig, "Category Analysis"

    def _create_time_series_chart(self, data):
        """Create time series trends chart with improved formatting"""
        if "timestamp" not in data.columns:
            return None, None

        # Convert to datetime if needed
        if isinstance(data["timestamp"].iloc[0], str):
            data_copy = data.copy()
            data_copy["timestamp"] = pd.to_datetime(
                data_copy["timestamp"], errors="coerce"
            )
        else:
            data_copy = data

        # Group by date
        daily_counts = data_copy.groupby(data_copy["timestamp"].dt.date).size()

        fig = go.Figure(
            data=[
                go.Scatter(
                    x=daily_counts.index,
                    y=daily_counts.values,
                    mode="lines+markers",
                    line=dict(color="#1f4e79", width=3),
                    marker=dict(color="#1f4e79", size=6),
                    fill="tozeroy",
                    fillcolor="rgba(31, 78, 121, 0.1)",
                )
            ]
        )

        fig.update_layout(
            title="Daily Social Media Activity Trends",
            xaxis_title="Date",
            yaxis_title="Number of Posts",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=500,
            hovermode="x unified",
        )

        # Format x-axis for better date display
        fig.update_xaxes(
            tickangle=-45,
            tickformat="%Y-%m-%d",
            dtick=(
                "D1" if len(daily_counts) <= 30 else "D7"
            ),  # Daily ticks if <= 30 days, weekly otherwise
        )

        return fig, "Daily Social Media Activity Trends"

    def _create_geographic_chart(self, data):
        """Create geographic distribution chart with improved formatting"""
        if "state" not in data.columns:
            return None, None

        state_counts = data["state"].value_counts().head(10)

        fig = go.Figure(
            data=[
                go.Bar(
                    x=state_counts.values,
                    y=state_counts.index,
                    orientation="h",
                    marker_color="#17a2b8",
                    text=state_counts.values,
                    textposition="inside",
                    textfont=dict(color="white", size=11),
                )
            ]
        )

        fig.update_layout(
            title="Top 10 States by Social Media Activity",
            xaxis_title="Number of Posts",
            yaxis_title="State",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=max(500, len(state_counts) * 50),
            yaxis=dict(categoryorder="total ascending"),
            margin=dict(l=150),  # More space for state names
        )

        return fig, "Geographic Distribution Analysis"

    def _create_engagement_chart(self, data):
        """Create engagement metrics chart with improved formatting"""
        if "engagement_score" not in data.columns:
            return None, None

        fig = go.Figure(
            data=[
                go.Histogram(
                    x=data["engagement_score"],
                    nbinsx=20,
                    marker_color="#17a2b8",
                    opacity=0.8,
                    marker_line=dict(color="white", width=1),
                )
            ]
        )

        # Add mean line
        mean_engagement = data["engagement_score"].mean()
        fig.add_vline(
            x=mean_engagement,
            line_dash="dash",
            line_color="red",
            annotation_text=f"Mean: {mean_engagement:.2f}",
            annotation_position="top",
        )

        fig.update_layout(
            title="Social Media Engagement Score Distribution",
            xaxis_title="Engagement Score",
            yaxis_title="Number of Posts",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=500,
            bargap=0.1,
        )

        return fig, "Engagement Score Distribution Analysis"

    def _create_platform_chart(self, data):
        """Create platform activity chart with improved formatting"""
        if "platform" not in data.columns:
            return None, None

        platform_counts = data["platform"].value_counts()

        # Platform brand colors
        platform_colors = {
            "facebook": "#3b5998",
            "instagram": "#e4405f",
            "x": "#1da1f2",
            "tiktok": "#000000",
            "twitter": "#1da1f2",
        }

        colors = [
            platform_colors.get(platform.lower(), "#1f4e79")
            for platform in platform_counts.index
        ]

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=platform_counts.index,
                    values=platform_counts.values,
                    hole=0.3,
                    marker=dict(colors=colors, line=dict(color="white", width=2)),
                    textinfo="label+percent+value",
                    textfont=dict(color="black", size=12),
                )
            ]
        )

        fig.update_layout(
            title="Social Media Platform Distribution",
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(color="black", family="Arial", size=12),
            height=600,
        )

        return fig, "Platform Activity Distribution"

    def create_social_media_charts(self, data):
        """Create charts for social media analysis"""
        charts = []

        try:
            # 1. Sentiment Distribution Pie Chart
            if "sentiment" in data.columns:
                sentiment_counts = data["sentiment"].value_counts()
                fig1 = px.pie(
                    values=sentiment_counts.values,
                    names=sentiment_counts.index,
                    title="Sentiment Distribution Analysis",
                    color_discrete_map={
                        "positive": "#28a745",
                        "negative": "#dc3545",
                        "neutral": "#ffc107",
                    },
                )
                fig1.update_traces(textposition="inside", textinfo="percent+label")
                charts.append((fig1, "Social Media Sentiment Distribution"))

            # 2. Category Distribution Bar Chart
            if "category" in data.columns:
                category_counts = data["category"].value_counts()
                fig2 = px.bar(
                    x=category_counts.index,
                    y=category_counts.values,
                    title="Content Category Analysis",
                    labels={"x": "Category", "y": "Number of Posts"},
                )
                fig2.update_layout(xaxis_tickangle=-45)
                charts.append((fig2, "Content Category Distribution"))

            # 3. Platform Distribution
            if "platform" in data.columns:
                platform_counts = data["platform"].value_counts()
                fig3 = px.pie(
                    values=platform_counts.values,
                    names=platform_counts.index,
                    title="Platform Distribution",
                )
                charts.append((fig3, "Social Media Platform Distribution"))

            # 4. State-wise Analysis
            if "state" in data.columns:
                state_counts = data["state"].value_counts().head(10)
                fig4 = px.bar(
                    x=state_counts.values,
                    y=state_counts.index,
                    orientation="h",
                    title="Top 10 States by Social Media Activity",
                    labels={"x": "Number of Posts", "y": "State"},
                )
                charts.append((fig4, "State-wise Social Media Activity"))

            # 5. Timeline Analysis
            if "timestamp" in data.columns:
                data["date"] = pd.to_datetime(data["timestamp"]).dt.date
                daily_counts = data.groupby("date").size().reset_index(name="posts")
                fig5 = px.line(
                    daily_counts,
                    x="date",
                    y="posts",
                    title="Daily Social Media Post Volume",
                    labels={"date": "Date", "posts": "Number of Posts"},
                )
                charts.append((fig5, "Daily Post Volume Timeline"))

        except Exception as e:
            st.error(f"Error creating charts: {str(e)}")

        return charts

    def create_comprehensive_social_media_report(
        self, data, metadata, ai_recommendations, config=None
    ):
        """Create a comprehensive Word report for social media analysis with customization"""
        if config is None:
            # Default configuration
            config = {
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

        doc = self.create_word_document()

        # Title Page
        title = doc.add_paragraph("ROYAL MALAYSIA POLICE (PDRM)", style="PDRM Title")
        doc.add_paragraph(
            config.get("report_title", "Social Media Analytics Report"),
            style="PDRM Title",
        )
        doc.add_paragraph()

        # Report metadata
        doc.add_paragraph(
            f"Report Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}"
        )
        doc.add_paragraph(
            f"Analysis Period: {metadata.get('date_range', {}).get('start', 'N/A')} to {metadata.get('date_range', {}).get('end', 'N/A')}"
        )
        doc.add_paragraph(f"Total Posts Analyzed: {len(data):,}")
        doc.add_paragraph()

        doc.add_page_break()

        # Executive Summary
        doc.add_paragraph("EXECUTIVE SUMMARY", style="PDRM Header")
        doc.add_paragraph(
            f"""
This report provides a comprehensive analysis of {len(data):,} social media posts related to PDRM activities and public perception. The analysis covers sentiment trends, content categorization, geographic distribution, and platform performance metrics.

Key findings include sentiment distribution across different categories, engagement patterns, and regional variations in social media activity. This analysis serves as a foundation for strategic communication planning and public relations enhancement.
        """
        )
        doc.add_paragraph()

        # Key Metrics Section
        doc.add_paragraph("KEY PERFORMANCE INDICATORS", style="PDRM Header")

        # Create metrics table
        table = doc.add_table(rows=1, cols=2)
        table.style = "Table Grid"

        # Headers
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = "Metric"
        hdr_cells[1].text = "Value"

        # Metrics data
        metrics = [
            ("Total Posts", f"{len(data):,}"),
            (
                "Date Range",
                f"{metadata.get('date_range', {}).get('start', 'N/A')} to {metadata.get('date_range', {}).get('end', 'N/A')}",
            ),
            (
                "Platforms Covered",
                str(
                    len(data["platform"].unique())
                    if "platform" in data.columns
                    else "N/A"
                ),
            ),
            (
                "States Covered",
                str(len(data["state"].unique()) if "state" in data.columns else "N/A"),
            ),
            (
                "Categories Analyzed",
                str(
                    len(data["category"].unique())
                    if "category" in data.columns
                    else "N/A"
                ),
            ),
        ]

        if "sentiment" in data.columns:
            sentiment_dist = data["sentiment"].value_counts(normalize=True) * 100
            for sentiment, percentage in sentiment_dist.items():
                metrics.append((f"{sentiment.title()} Sentiment", f"{percentage:.1f}%"))

        if "engagement_score" in data.columns:
            metrics.append(
                ("Average Engagement Score", f"{data['engagement_score'].mean():.2f}")
            )

        for metric, value in metrics:
            row_cells = table.add_row().cells
            row_cells[0].text = metric
            row_cells[1].text = value

        doc.add_paragraph()

        # Executive Summary (if configured)
        if config.get("executive_summary", True):
            doc.add_paragraph("EXECUTIVE SUMMARY", style="PDRM Header")
            exec_summary = f"""
This report analyzes {len(data):,} social media posts collected from {metadata.get('date_range', {}).get('start', 'N/A')} to {metadata.get('date_range', {}).get('end', 'N/A')}. 
The analysis covers multiple platforms and provides insights into public sentiment, engagement patterns, and trending topics related to PDRM activities.

Key findings include sentiment distribution, geographic coverage across {len(data['state'].unique()) if 'state' in data.columns else 'N/A'} states, 
and analysis of {len(data['category'].unique()) if 'category' in data.columns else 'N/A'} different categories of public engagement.
"""
            doc.add_paragraph(exec_summary)
            doc.add_paragraph()

        # Add Charts Section (if configured)
        if config.get("include_charts", True):
            doc.add_paragraph("DATA VISUALIZATION ANALYSIS", style="PDRM Header")

            # Get selected chart types or use all
            selected_charts = config.get(
                "chart_types",
                ["Sentiment Distribution", "Category Analysis", "Time Series Trends"],
            )

            charts = self.create_filtered_social_media_charts(data, selected_charts)

            for fig, title in charts:
                self.add_chart_to_doc(doc, fig, title)

        # Detailed Analysis Section
        doc.add_paragraph("DETAILED ANALYSIS", style="PDRM Header")

        # Sentiment Analysis
        if "sentiment" in data.columns:
            doc.add_paragraph("Sentiment Analysis", style="PDRM Subheader")
            sentiment_summary = data["sentiment"].value_counts()
            sentiment_text = f"""
The sentiment analysis reveals the following distribution:
"""
            for sentiment, count in sentiment_summary.items():
                percentage = (count / len(data)) * 100
                sentiment_text += (
                    f"• {sentiment.title()}: {count:,} posts ({percentage:.1f}%)\n"
                )

            doc.add_paragraph(sentiment_text)
            doc.add_paragraph()

        # Category Analysis
        if "category" in data.columns:
            doc.add_paragraph("Content Category Analysis", style="PDRM Subheader")
            category_summary = data["category"].value_counts()
            category_text = f"""
The content categorization shows the following patterns:
"""
            for category, count in category_summary.items():
                percentage = (count / len(data)) * 100
                category_text += f"• {category.replace('_', ' ').title()}: {count:,} posts ({percentage:.1f}%)\n"

            doc.add_paragraph(category_text)
            doc.add_paragraph()

        # Geographic Analysis
        if "state" in data.columns:
            doc.add_paragraph("Geographic Distribution", style="PDRM Subheader")
            top_states = data["state"].value_counts().head(5)
            geo_text = f"""
Top 5 states by social media activity:
"""
            for state, count in top_states.items():
                percentage = (count / len(data)) * 100
                geo_text += f"• {state}: {count:,} posts ({percentage:.1f}%)\n"

            doc.add_paragraph(geo_text)
            doc.add_paragraph()

        # AI Recommendations Section
        if ai_recommendations:
            doc.add_paragraph(
                "AI-POWERED STRATEGIC RECOMMENDATIONS", style="PDRM Header"
            )
            doc.add_paragraph(ai_recommendations)
            doc.add_paragraph()

        # Sample Posts Section
        doc.add_paragraph("SAMPLE POSTS ANALYSIS", style="PDRM Header")

        if "engagement_score" in data.columns:
            doc.add_paragraph("Top Engaging Posts", style="PDRM Subheader")
            top_posts = data.nlargest(5, "engagement_score")
        else:
            doc.add_paragraph("Recent Posts Sample", style="PDRM Subheader")
            top_posts = data.head(5)

        for idx, (_, post) in enumerate(top_posts.iterrows(), 1):
            post_text = f"""
Post {idx}:
Content: {post.get('content', 'N/A')[:200]}{'...' if len(str(post.get('content', ''))) > 200 else ''}
Platform: {post.get('platform', 'N/A')}
Sentiment: {post.get('sentiment', 'N/A')}
Category: {post.get('category', 'N/A')}
State: {post.get('state', 'N/A')}
Engagement Score: {post.get('engagement_score', 'N/A')}
            """
            doc.add_paragraph(post_text)

        doc.add_paragraph()

        # Footer
        doc.add_paragraph("---")
        doc.add_paragraph("This report was generated by the PDRM AI Analytics System.")
        doc.add_paragraph(f"Report ID: PDRM-{datetime.now().strftime('%Y%m%d%H%M%S')}")

        return doc

    def create_news_analytics_report(self, social_data, news_data, ai_recommendations):
        """Create a comprehensive Word report for news analytics"""
        doc = self.create_word_document()

        # Title Page
        title = doc.add_paragraph("ROYAL MALAYSIA POLICE (PDRM)", style="PDRM Title")
        doc.add_paragraph(
            "News Analytics & Public Sentiment Report", style="PDRM Title"
        )
        doc.add_paragraph()

        # Report metadata
        doc.add_paragraph(
            f"Report Generated: {datetime.now().strftime('%B %d, %Y at %H:%M')}"
        )
        doc.add_paragraph(f"News Articles Analyzed: {len(news_data):,}")
        doc.add_paragraph(f"Social Media Posts Analyzed: {len(social_data):,}")
        doc.add_paragraph()

        doc.add_page_break()

        # Executive Summary
        doc.add_paragraph("EXECUTIVE SUMMARY", style="PDRM Header")
        doc.add_paragraph(
            f"""
This report analyzes {len(news_data):,} news articles and their correlation with {len(social_data):,} social media posts to understand public perception and media coverage of PDRM activities. The analysis provides insights into news sentiment trends, media coverage patterns, and public reaction to news events.
        """
        )
        doc.add_paragraph()

        # News Analysis Section
        doc.add_paragraph("NEWS COVERAGE ANALYSIS", style="PDRM Header")

        if len(news_data) > 0:
            # Create news metrics table
            table = doc.add_table(rows=1, cols=2)
            table.style = "Table Grid"

            # Headers
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = "News Metric"
            hdr_cells[1].text = "Value"

            # News metrics
            news_metrics = [
                ("Total Articles", str(len(news_data))),
                (
                    "Date Range",
                    f"{news_data['published_date'].min()[:10] if 'published_date' in news_data.columns else 'N/A'} to {news_data['published_date'].max()[:10] if 'published_date' in news_data.columns else 'N/A'}",
                ),
                (
                    "Average Article Length",
                    (
                        f"{news_data['content'].str.len().mean():.0f} characters"
                        if "content" in news_data.columns
                        else "N/A"
                    ),
                ),
            ]

            if "sentiment" in news_data.columns:
                sentiment_dist = (
                    news_data["sentiment"].value_counts(normalize=True) * 100
                )
                for sentiment, percentage in sentiment_dist.items():
                    news_metrics.append(
                        (f"{sentiment.title()} News Sentiment", f"{percentage:.1f}%")
                    )

            for metric, value in news_metrics:
                row_cells = table.add_row().cells
                row_cells[0].text = metric
                row_cells[1].text = value

            doc.add_paragraph()

            # Add News Analytics Charts
            doc.add_paragraph("NEWS ANALYTICS VISUALIZATIONS", style="PDRM Header")

            # Create default chart types for news analytics
            default_chart_types = [
                "News Sources Distribution",
                "Topic Analysis",
                "Publication Timeline",
                "Sentiment Trends",
            ]

            # Generate and add charts
            try:
                charts = self.create_filtered_news_analytics_charts(
                    news_data, default_chart_types
                )

                for fig, chart_title in charts:
                    if fig:
                        self.add_chart_to_doc(doc, fig, chart_title)
                        doc.add_paragraph()

                if not charts:
                    doc.add_paragraph(
                        "Note: Charts could not be generated due to insufficient data."
                    )

            except Exception as e:
                doc.add_paragraph(
                    f"Note: Charts could not be generated due to data formatting issues: {str(e)}"
                )

            doc.add_paragraph()

            # News Articles Summary
            doc.add_paragraph("NEWS ARTICLES SUMMARY", style="PDRM Subheader")

            for idx, (_, article) in enumerate(news_data.head(10).iterrows(), 1):
                article_text = f"""
Article {idx}:
Title: {article.get('title', 'N/A')}
Source URL: {article.get('url', 'N/A')}
Published: {article.get('published_date', 'N/A')[:10] if article.get('published_date') else 'N/A'}
Sentiment: {article.get('sentiment', 'N/A')}
Summary: {article.get('content', 'N/A')[:300] if article.get('content') else 'N/A'}{'...' if len(str(article.get('content', ''))) > 300 else ''}
                """
                doc.add_paragraph(article_text)
                doc.add_paragraph()

        # AI Recommendations Section
        if ai_recommendations:
            doc.add_paragraph(
                "AI-POWERED NEWS STRATEGY RECOMMENDATIONS", style="PDRM Header"
            )
            doc.add_paragraph(ai_recommendations)
            doc.add_paragraph()

        # Social Media Impact Analysis
        if len(social_data) > 0:
            doc.add_paragraph("SOCIAL MEDIA IMPACT ANALYSIS", style="PDRM Header")

            # Create social media impact table
            if "sentiment" in social_data.columns:
                social_sentiment = (
                    social_data["sentiment"].value_counts(normalize=True) * 100
                )

                impact_text = f"""
Social media sentiment analysis shows public reaction to news coverage:

"""
                for sentiment, percentage in social_sentiment.items():
                    impact_text += (
                        f"• {sentiment.title()} Sentiment: {percentage:.1f}%\n"
                    )

                doc.add_paragraph(impact_text)

        # Reference Links Section
        if len(news_data) > 0 and "url" in news_data.columns:
            doc.add_paragraph("REFERENCE NEWS LINKS", style="PDRM Header")
            doc.add_paragraph(
                "The following news articles were analyzed in this report:"
            )
            doc.add_paragraph()

            for idx, (_, article) in enumerate(news_data.iterrows(), 1):
                if article.get("url"):
                    link_text = f"{idx}. {article.get('title', 'Untitled')}\n   URL: {article.get('url', 'N/A')}\n   Date: {article.get('published_date', 'N/A')[:10] if article.get('published_date') else 'N/A'}"
                    doc.add_paragraph(link_text)

        # Footer
        doc.add_paragraph("---")
        doc.add_paragraph("This report was generated by the PDRM AI Analytics System.")
        doc.add_paragraph(
            f"Report ID: PDRM-NEWS-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        )

        return doc

    def save_document_to_bytes(self, doc):
        """Save Word document to bytes for download"""
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        return buffer.getvalue()


def get_enhanced_report_generator():
    """Get instance of enhanced report generator"""
    return EnhancedWordReportGenerator()
