import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta


def format_number(num):
    """Format numbers with appropriate suffixes (K, M, B)"""
    if pd.isna(num):
        return "0"

    num = float(num)
    if abs(num) >= 1_000_000_000:
        return f"{num/1_000_000_000:.1f}B"
    elif abs(num) >= 1_000_000:
        return f"{num/1_000_000:.1f}M"
    elif abs(num) >= 1_000:
        return f"{num/1_000:.1f}K"
    else:
        return f"{num:.0f}"


def calculate_engagement_rate(likes, shares, comments, followers=1000):
    """Calculate engagement rate from social media metrics"""
    total_engagement = (likes or 0) + (shares or 0) + (comments or 0)
    return (total_engagement / max(followers, 1)) * 100


class DashboardComponents:
    def __init__(self):
        # Professional government color scheme
        self.color_scheme = {
            "primary": "#1f4e79",
            "secondary": "#2d5aa0",
            "tertiary": "#4a6fa5",
            "success": "#28a745",
            "warning": "#ffc107",
            "danger": "#dc3545",
            "info": "#17a2b8",
            "light": "#f8f9fa",
            "dark": "#343a40",
            "muted": "#6c757d",
            "white": "#ffffff",
        }

        # Enhanced professional color palettes
        self.sentiment_colors = {
            "positive": "#28a745",  # Green
            "neutral": "#6c757d",  # Gray
            "negative": "#dc3545",  # Red
        }

        self.platform_colors = {
            "Instagram": "#E4405F",
            "X": "#1DA1F2",
            "TikTok": "#000000",
            "Facebook": "#1877F2",
        }

        # Enhanced category colors for new categories
        self.category_colors = {
            "complaint": "#dc3545",  # Red
            "compliment": "#28a745",  # Green
            "traffic_related": "#ffc107",  # Yellow/Orange
            "service_request": "#17a2b8",  # Teal
            "general_observation": "#6c757d",  # Gray
        }

        # Professional chart styling
        self.chart_config = {
            "font_family": "Arial, sans-serif",
            "title_font_size": 16,
            "axis_font_size": 12,
            "legend_font_size": 11,
            "margin": {"t": 60, "b": 50, "l": 60, "r": 50},
            "grid_color": "#e9ecef",
            "background_color": "#ffffff",
            "paper_bgcolor": "#ffffff",
        }

        # Professional layout settings
        self.layout_config = {
            "showlegend": True,
            "hovermode": "x unified",
            "font": {"family": "Arial, sans-serif", "size": 12, "color": "#343a40"},
            "title": {"font": {"size": 16, "color": "#1f4e79"}},
            "xaxis": {
                "title": {"font": {"size": 12}},
                "gridcolor": "#f0f0f0",
                "linecolor": "#dee2e6",
            },
            "yaxis": {
                "title": {"font": {"size": 12}},
                "gridcolor": "#f0f0f0",
                "linecolor": "#dee2e6",
            },
            "plot_bgcolor": "#ffffff",
            "paper_bgcolor": "#ffffff",
        }

    def render_main_dashboard(self, data):
        """Render the main dashboard with all components"""
        if data is None or len(data) == 0:
            st.warning("No data available for the selected filters.")
            return

        # Key Metrics Section
        self.render_key_metrics(data)

        # Charts Section
        st.header("📊 Analytics Overview")

        # Add Dataset Overview boxes
        st.subheader("📈 Dataset Overview")

        # Calculate overview metrics
        recent_hours = 24
        recent_data = data[
            pd.to_datetime(data["timestamp"])
            > (pd.Timestamp.now() - pd.Timedelta(hours=recent_hours))
        ]
        recent_count = len(recent_data)

        # Platform distribution
        platform_data = data["platform"].value_counts()
        top_platform = platform_data.index[0] if len(platform_data) > 0 else "N/A"

        # Location data
        location_data = data["location"].value_counts()
        top_location = location_data.index[0] if len(location_data) > 0 else "N/A"

        # Engagement insights
        high_engagement = len(
            data[data["engagement_score"] > data["engagement_score"].quantile(0.8)]
        )

        # Create dataset overview boxes
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(
                f"""
                <div class="overview-box" style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);">
                    <div class="overview-title">📊 Data Sources</div>
                    <div class="overview-value">{data['platform'].nunique()}</div>
                    <div class="overview-detail">Top: {top_platform}</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col2:
            st.markdown(
                f"""
                <div class="overview-box" style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);">
                    <div class="overview-title">📍 Locations</div>
                    <div class="overview-value">{data['location'].nunique()}</div>
                    <div class="overview-detail">Primary: {top_location}</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col3:
            st.markdown(
                f"""
                <div class="overview-box" style="background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%);">
                    <div class="overview-title">🔥 High Engagement</div>
                    <div class="overview-value">{high_engagement}</div>
                    <div class="overview-detail">{(high_engagement/len(data)*100):.1f}% of posts</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col4:
            st.markdown(
                f"""
                <div class="overview-box" style="background: linear-gradient(135deg, #89f7fe 0%, #66a6ff 100%);">
                    <div class="overview-title">⏰ Recent Activity</div>
                    <div class="overview-value">{recent_count}</div>
                    <div class="overview-detail">Last {recent_hours} hours</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)

        # First row of charts
        col1, col2 = st.columns(2)
        with col1:
            self.render_sentiment_distribution(data)
        with col2:
            self.render_platform_breakdown(data)

        # Second row of charts
        col1, col2 = st.columns(2)
        with col1:
            self.render_timeline_chart(data)
        with col2:
            self.render_category_analysis(data)

        # Third row - detailed analytics
        st.header("🔍 Detailed Analytics")

        col1, col2 = st.columns(2)
        with col1:
            self.render_engagement_analysis(data)
        with col2:
            self.render_location_analysis(data)

        # Trending topics and insights
        self.render_trending_analysis(data)

        # Recent posts table
        self.render_recent_posts(data)

    def render_key_metrics(self, data):
        """Render key performance indicators with interactive boxes"""
        st.header("🎯 Key Performance Indicators")

        # Calculate metrics
        total_posts = len(data)
        total_engagement = data["engagement_score"].sum()
        avg_engagement = data["engagement_score"].mean()

        # Sentiment distribution
        sentiment_counts = data["sentiment"].value_counts()
        positive_pct = (sentiment_counts.get("positive", 0) / total_posts) * 100
        negative_pct = (sentiment_counts.get("negative", 0) / total_posts) * 100
        neutral_pct = (sentiment_counts.get("neutral", 0) / total_posts) * 100

        # Platform count
        platform_count = data["platform"].nunique()

        # Time period
        date_range = pd.to_datetime(data["timestamp"])
        days_analyzed = (date_range.max() - date_range.min()).days + 1

        # Create interactive KPI boxes
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(
                f"""
                <div class="kpi-box" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                    <div class="kpi-title">📊 Total Mentions</div>
                    <div class="kpi-value">{format_number(total_posts)}</div>
                    <div class="kpi-delta">+{total_posts//days_analyzed if days_analyzed > 0 else 0}/day average</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col2:
            st.markdown(
                f"""
                <div class="kpi-box" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                    <div class="kpi-title">😊 Positive Sentiment</div>
                    <div class="kpi-value">{positive_pct:.1f}%</div>
                    <div class="kpi-delta">{positive_pct - negative_pct:+.1f}% vs negative</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

        with col3:
            st.markdown(
                f"""
                <div class="kpi-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                    <div class="kpi-title">💬 Total Engagement</div>
                    <div class="kpi-value">{format_number(total_engagement)}</div>
                    <div class="kpi-delta">Avg: {format_number(avg_engagement)}</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

            # Add engagement explanation
            with st.expander("ℹ️ How is Total Engagement calculated?"):
                st.markdown(
                    f"""
                **Total Engagement: {format_number(total_engagement)}**
                
                This represents the sum of all `engagement_score` values across {total_posts:,} social media posts.
                
                **Calculation:**
                - Each post has likes + shares + comments = engagement_score  
                - Platform ranges: X (5-500), Facebook (10-800), Instagram (20-1,200), TikTok (50-2,000)
                - Sentiment multipliers: Negative +40%, Positive -20%
                - **Total = Sum of all individual post engagement scores**
                
                **Average per post: {format_number(avg_engagement)}**
                """
                )

        with col4:
            st.markdown(
                f"""
                <div class="kpi-box" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                    <div class="kpi-title">📱 Active Platforms</div>
                    <div class="kpi-value">{platform_count}</div>
                    <div class="kpi-delta">{days_analyzed} days analyzed</div>
                </div>
            """,
                unsafe_allow_html=True,
            )

    def render_sentiment_distribution(self, data):
        """Render enhanced sentiment distribution chart"""
        st.subheader("� Sentiment Distribution")

        sentiment_counts = data["sentiment"].value_counts()
        total_posts = len(data)

        # Create enhanced donut chart
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=[label.title() for label in sentiment_counts.index],
                    values=sentiment_counts.values,
                    hole=0.5,
                    marker=dict(
                        colors=[
                            self.sentiment_colors[label]
                            for label in sentiment_counts.index
                        ],
                        line=dict(color=self.color_scheme["white"], width=2),
                    ),
                    textinfo="label+percent+value",
                    textfont=dict(size=13, color=self.color_scheme["dark"]),
                    textposition="outside",
                    hovertemplate="<b>%{label}</b><br>"
                    + "Posts: %{value}<br>"
                    + "Percentage: %{percent}<br>"
                    + "<extra></extra>",
                )
            ]
        )

        # Add center text with total
        fig.add_annotation(
            text=f"<b>{format_number(total_posts)}</b><br><span style='font-size:12px'>Total Posts</span>",
            x=0.5,
            y=0.5,
            font=dict(size=16, color=self.color_scheme["primary"]),
            showarrow=False,
        )

        # Professional layout
        fig.update_layout(
            title=dict(
                text="<b>Sentiment Analysis Overview</b>",
                x=0.5,
                font=dict(size=16, color=self.color_scheme["primary"]),
            ),
            font=dict(family="Arial, sans-serif", size=12),
            height=400,
            margin=dict(t=60, b=50, l=60, r=50),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                font=dict(size=11),
            ),
        )

        st.plotly_chart(fig, use_container_width=True)

    def render_platform_breakdown(self, data):
        """Render enhanced platform breakdown chart"""
        st.subheader("📱 Platform Analytics")

        platform_data = (
            data.groupby("platform")
            .agg(
                {
                    "post_id": "count",
                    "engagement_score": "mean",
                    "likes": "sum",
                    "shares": "sum",
                    "comments": "sum",
                }
            )
            .round(1)
        )

        platform_data.columns = [
            "Posts",
            "Avg Engagement",
            "Total Likes",
            "Total Shares",
            "Total Comments",
        ]

        # Create enhanced subplot
        fig = make_subplots(
            rows=2,
            cols=2,
            subplot_titles=(
                "<b>Posts by Platform</b>",
                "<b>Average Engagement Score</b>",
                "<b>Total Interactions</b>",
                "<b>Engagement Rate Comparison</b>",
            ),
            specs=[
                [{"type": "bar"}, {"type": "bar"}],
                [{"type": "bar"}, {"type": "bar"}],
            ],
            vertical_spacing=0.15,
            horizontal_spacing=0.1,
        )

        # Posts count with enhanced styling
        fig.add_trace(
            go.Bar(
                x=platform_data.index,
                y=platform_data["Posts"],
                name="Posts",
                marker=dict(
                    color=[
                        self.platform_colors.get(platform, self.color_scheme["muted"])
                        for platform in platform_data.index
                    ],
                    line=dict(color=self.color_scheme["white"], width=1),
                ),
                text=platform_data["Posts"],
                textposition="outside",
                textfont=dict(size=11),
                hovertemplate="<b>%{x}</b><br>Posts: %{y}<extra></extra>",
                showlegend=False,
            ),
            row=1,
            col=1,
        )

        # Average engagement with enhanced styling
        fig.add_trace(
            go.Bar(
                x=platform_data.index,
                y=platform_data["Avg Engagement"],
                name="Avg Engagement",
                marker=dict(
                    color=[
                        self.platform_colors.get(platform, self.color_scheme["muted"])
                        for platform in platform_data.index
                    ],
                    line=dict(color=self.color_scheme["white"], width=1),
                    opacity=0.8,
                ),
                text=[f"{val:.0f}" for val in platform_data["Avg Engagement"]],
                textposition="outside",
                textfont=dict(size=11),
                hovertemplate="<b>%{x}</b><br>Avg Engagement: %{y:.1f}<extra></extra>",
                showlegend=False,
            ),
            row=1,
            col=2,
        )

        # Total interactions (stacked)
        for i, interaction_type in enumerate(
            ["Total Likes", "Total Shares", "Total Comments"]
        ):
            fig.add_trace(
                go.Bar(
                    x=platform_data.index,
                    y=platform_data[interaction_type],
                    name=interaction_type.replace("Total ", ""),
                    marker=dict(
                        color=["#28a745", "#ffc107", "#17a2b8"][i],
                        line=dict(color=self.color_scheme["white"], width=1),
                    ),
                    hovertemplate=f"<b>%{{x}}</b><br>{interaction_type}: %{{y}}<extra></extra>",
                ),
                row=2,
                col=1,
            )

        # Engagement rate calculation and visualization
        engagement_rates = []
        for platform in platform_data.index:
            total_interactions = (
                platform_data.loc[platform, "Total Likes"]
                + platform_data.loc[platform, "Total Shares"]
                + platform_data.loc[platform, "Total Comments"]
            )
            posts = platform_data.loc[platform, "Posts"]
            rate = (total_interactions / posts) if posts > 0 else 0
            engagement_rates.append(rate)

        fig.add_trace(
            go.Bar(
                x=platform_data.index,
                y=engagement_rates,
                name="Engagement Rate",
                marker=dict(
                    color=[
                        self.platform_colors.get(platform, self.color_scheme["muted"])
                        for platform in platform_data.index
                    ],
                    line=dict(color=self.color_scheme["white"], width=1),
                    pattern=dict(shape="/", bgcolor=self.color_scheme["white"]),
                ),
                text=[f"{rate:.1f}" for rate in engagement_rates],
                textposition="outside",
                textfont=dict(size=11),
                hovertemplate="<b>%{x}</b><br>Engagement Rate: %{y:.1f}<extra></extra>",
                showlegend=False,
            ),
            row=2,
            col=2,
        )

        # Professional layout
        fig.update_layout(
            height=500,
            margin=dict(t=60, b=50, l=60, r=50),
            font=dict(family="Arial, sans-serif", size=12),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            showlegend=True,
            legend=dict(
                orientation="h", yanchor="bottom", y=-0.15, xanchor="center", x=0.5
            ),
            barmode="stack",  # For the interactions chart
        )

        # Update subplot titles
        for i in range(1, 5):
            row = 1 if i <= 2 else 2
            col = i if i <= 2 else i - 2
            fig.update_xaxes(
                title_font=dict(size=12),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                row=row,
                col=col,
            )
            fig.update_yaxes(
                title_font=dict(size=12),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                row=row,
                col=col,
            )

        st.plotly_chart(fig, use_container_width=True)

    def render_timeline_chart(self, data):
        """Render enhanced timeline analysis chart"""
        st.subheader("� Timeline Trends")

        # Prepare timeline data
        data_copy = data.copy()
        data_copy["date"] = pd.to_datetime(data_copy["timestamp"]).dt.date

        # Daily sentiment counts and rolling averages
        timeline_data = (
            data_copy.groupby(["date", "sentiment"]).size().unstack(fill_value=0)
        )

        # Calculate 3-day rolling average for smoother trends
        timeline_smooth = timeline_data.rolling(window=3, center=True).mean()

        fig = go.Figure()

        # Add trend lines with enhanced styling
        for sentiment in ["positive", "neutral", "negative"]:
            if sentiment in timeline_data.columns:
                # Raw data as markers
                fig.add_trace(
                    go.Scatter(
                        x=timeline_data.index,
                        y=timeline_data[sentiment],
                        mode="markers",
                        name=f"{sentiment.title()} (Daily)",
                        marker=dict(
                            color=self.sentiment_colors[sentiment],
                            size=6,
                            opacity=0.6,
                            line=dict(color=self.color_scheme["white"], width=1),
                        ),
                        hovertemplate=f"<b>{sentiment.title()}</b><br>"
                        + "Date: %{x}<br>"
                        + "Posts: %{y}<br>"
                        + "<extra></extra>",
                        showlegend=False,
                    )
                )

                # Smooth trend line
                fig.add_trace(
                    go.Scatter(
                        x=timeline_smooth.index,
                        y=timeline_smooth[sentiment],
                        mode="lines",
                        name=f"{sentiment.title()} (Trend)",
                        line=dict(
                            color=self.sentiment_colors[sentiment],
                            width=3,
                            shape="spline",
                            smoothing=0.3,
                        ),
                        hovertemplate=f"<b>{sentiment.title()} Trend</b><br>"
                        + "Date: %{x}<br>"
                        + "Posts: %{y:.1f}<br>"
                        + "<extra></extra>",
                    )
                )

        # Add volume area chart
        total_daily = timeline_data.sum(axis=1)
        fig.add_trace(
            go.Scatter(
                x=total_daily.index,
                y=total_daily,
                mode="lines",
                name="Total Volume",
                line=dict(color=self.color_scheme["muted"], width=1),
                fill="tozeroy",
                fillcolor=f"rgba({int(self.color_scheme['muted'][1:3], 16)}, "
                f"{int(self.color_scheme['muted'][3:5], 16)}, "
                f"{int(self.color_scheme['muted'][5:7], 16)}, 0.1)",
                hovertemplate="<b>Total Posts</b><br>"
                + "Date: %{x}<br>"
                + "Posts: %{y}<br>"
                + "<extra></extra>",
                yaxis="y2",
            )
        )

        # Professional layout with dual y-axis
        fig.update_layout(
            title=dict(
                text="<b>Daily Sentiment Trends & Post Volume</b>",
                x=0.5,
                font=dict(size=16, color=self.color_scheme["primary"]),
            ),
            xaxis=dict(
                title="<b>Date</b>",
                title_font=dict(size=12),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                showgrid=True,
            ),
            yaxis=dict(
                title="<b>Sentiment Posts</b>",
                title_font=dict(size=12),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                side="left",
            ),
            yaxis2=dict(
                title="<b>Total Volume</b>",
                title_font=dict(size=12),
                overlaying="y",
                side="right",
                showgrid=False,
            ),
            height=400,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(family="Arial, sans-serif", size=12),
            plot_bgcolor="#ffffff",
            paper_bgcolor="#ffffff",
            hovermode="x unified",
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=-0.2,
                xanchor="center",
                x=0.5,
                font=dict(size=11),
            ),
        )

        st.plotly_chart(fig, use_container_width=True)

    def render_category_analysis(self, data):
        """Render enhanced content category analysis"""
        st.subheader("🏷️ Content Categories")

        # Get category data with proper formatting
        category_sentiment = (
            data.groupby(["category", "sentiment"]).size().unstack(fill_value=0)
        )

        # Format category names for display
        formatted_categories = []
        for cat in category_sentiment.index:
            formatted = cat.replace("_", " ").title()
            if formatted == "Traffic Related":
                formatted = "Traffic-Related"
            elif formatted == "Service Request":
                formatted = "Service Requests"
            elif formatted == "General Observation":
                formatted = "General Observations"
            formatted_categories.append(formatted)

        # Create enhanced stacked bar chart
        fig = go.Figure()

        for sentiment in ["positive", "neutral", "negative"]:
            if sentiment in category_sentiment.columns:
                fig.add_trace(
                    go.Bar(
                        name=sentiment.title(),
                        x=formatted_categories,
                        y=category_sentiment[sentiment],
                        marker=dict(
                            color=self.sentiment_colors[sentiment],
                            line=dict(color=self.color_scheme["white"], width=1),
                        ),
                        text=category_sentiment[sentiment],
                        textposition="inside",
                        textfont=dict(color="white", size=11),
                        hovertemplate=f"<b>%{{x}}</b><br>"
                        + f"{sentiment.title()}: %{{y}}<br>"
                        + "<extra></extra>",
                    )
                )

        # Calculate percentages for annotation
        totals = category_sentiment.sum(axis=1)

        # Professional layout
        fig.update_layout(
            title=dict(
                text="<b>Content Categories by Sentiment</b>",
                x=0.5,
                font=dict(size=16, color=self.color_scheme["primary"]),
            ),
            xaxis=dict(
                title="<b>Content Category</b>",
                title_font=dict(size=12),
                tickangle=-45,
                tickfont=dict(size=10),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                tickmode="array",
                tickvals=list(range(len(formatted_categories))),
                ticktext=[
                    cat[:12] + "..." if len(cat) > 12 else cat
                    for cat in formatted_categories
                ],  # Truncate long category names
                automargin=True,
            ),
            yaxis=dict(
                title="<b>Number of Posts</b>",
                title_font=dict(size=12),
                gridcolor="#f0f0f0",
                linecolor="#dee2e6",
                tickfont=dict(size=10),
            ),
            barmode="stack",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="center",
                x=0.5,
                font=dict(size=11),
            ),
            plot_bgcolor="white",
            paper_bgcolor="white",
            height=500,  # Increased height
            margin=dict(
                t=80, b=150, l=80, r=50
            ),  # Increased margins for better spacing
            font=dict(size=10),
            hovermode="x unified",
        )

        # Add total annotations above bars
        for i, (cat, total) in enumerate(zip(formatted_categories, totals)):
            fig.add_annotation(
                x=cat,
                y=total + (total * 0.02),
                text=f"<b>{total}</b>",
                showarrow=False,
                font=dict(size=12, color=self.color_scheme["primary"]),
            )

        st.plotly_chart(fig, use_container_width=True)

    def render_engagement_analysis(self, data):
        """Render engagement analysis chart"""
        st.subheader("💬 Engagement Analysis")

        # Platform vs Sentiment engagement
        engagement_data = (
            data.groupby(["platform", "sentiment"])["engagement_score"]
            .mean()
            .unstack(fill_value=0)
        )

        fig = go.Figure()

        for sentiment in ["positive", "neutral", "negative"]:
            if sentiment in engagement_data.columns:
                fig.add_trace(
                    go.Bar(
                        name=sentiment.title(),
                        x=engagement_data.index,
                        y=engagement_data[sentiment],
                        marker_color=self.sentiment_colors[sentiment],
                        text=[f"{x:.0f}" for x in engagement_data[sentiment]],
                        textposition="outside",
                        textfont=dict(size=10),
                        hovertemplate="<b>%{x}</b><br>"
                        + f"{sentiment.title()}: %{{y:.1f}}<br>"
                        + "<extra></extra>",
                    )
                )

        fig.update_layout(
            title=dict(
                text="<b>Average Engagement by Platform & Sentiment</b>",
                x=0.5,
                font=dict(size=14, color=self.color_scheme["primary"]),
            ),
            xaxis=dict(
                title="<b>Platform</b>",
                title_font=dict(size=12),
                tickfont=dict(size=10),
                categoryorder="total descending",
            ),
            yaxis=dict(
                title="<b>Average Engagement Score</b>",
                title_font=dict(size=12),
                tickfont=dict(size=10),
            ),
            barmode="group",
            height=400,
            margin=dict(t=70, b=60, l=70, r=30),
            font=dict(size=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="center",
                x=0.5,
                font=dict(size=10),
            ),
            hovermode="x unified",
        )

        st.plotly_chart(fig, use_container_width=True)

    def render_location_analysis(self, data):
        """Render geographic analysis"""
        st.subheader("🗺️ Geographic Distribution")

        location_data = (
            data.groupby("location")
            .agg({"post_id": "count", "engagement_score": "mean"})
            .sort_values("post_id", ascending=False)
            .head(10)
        )

        location_data.columns = ["Posts", "Avg Engagement"]

        fig = make_subplots(
            rows=2,
            cols=1,
            subplot_titles=("Top Locations by Posts", "Average Engagement by Location"),
            vertical_spacing=0.15,
        )

        # Posts by location
        fig.add_trace(
            go.Bar(
                x=location_data.index,
                y=location_data["Posts"],
                name="Posts",
                marker_color=self.color_scheme["primary"],
                showlegend=False,
                text=location_data["Posts"],
                textposition="outside",
                textfont=dict(size=10),
                hovertemplate="<b>%{x}</b><br>Posts: %{y}<extra></extra>",
            ),
            row=1,
            col=1,
        )

        # Engagement by location
        fig.add_trace(
            go.Bar(
                x=location_data.index,
                y=location_data["Avg Engagement"],
                name="Avg Engagement",
                marker_color=self.color_scheme["info"],
                showlegend=False,
                text=[f"{x:.1f}" for x in location_data["Avg Engagement"]],
                textposition="outside",
                textfont=dict(size=10),
                hovertemplate="<b>%{x}</b><br>Avg Engagement: %{y:.1f}<extra></extra>",
            ),
            row=2,
            col=1,
        )

        fig.update_layout(
            height=600,  # Increased height for better visibility
            margin=dict(t=80, b=180, l=80, r=50),  # Increased bottom and left margins
            font=dict(size=10),
            plot_bgcolor="white",
            paper_bgcolor="white",
            showlegend=False,
            title_font_size=14,
        )

        # Update x-axes with better formatting
        fig.update_xaxes(
            tickangle=-45,
            tickfont=dict(size=9),
            title_font=dict(size=11),
            tickmode="array",  # Ensure all labels show
            tickvals=list(range(len(location_data.index))),
            ticktext=[
                str(x)[:15] + "..." if len(str(x)) > 15 else str(x)
                for x in location_data.index
            ],  # Truncate long names
            automargin=True,  # Auto-adjust margins
        )

        # Update y-axes
        fig.update_yaxes(
            title_font=dict(size=11), tickfont=dict(size=9), automargin=True
        )

        st.plotly_chart(fig, use_container_width=True)

    def render_trending_analysis(self, data):
        """Render trending topics and insights"""
        st.header("🔥 Trending Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📈 Top Engaged Posts")
            top_posts = data.nlargest(5, "engagement_score")[
                ["platform", "content", "engagement_score", "sentiment"]
            ]

            for idx, post in top_posts.iterrows():
                with st.container():
                    sentiment_color = self.sentiment_colors[post["sentiment"]]
                    st.markdown(
                        f"""
                    <div style="border-left: 4px solid {sentiment_color}; padding-left: 1rem; margin-bottom: 1rem;">
                        <strong>{post['platform']}</strong> | Engagement: {format_number(post['engagement_score'])} | 
                        <span style="color: {sentiment_color};">{post['sentiment'].title()}</span><br>
                        <em>"{post['content'][:100]}..."</em>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )

        with col2:
            st.subheader("⚠️ Sentiment Alerts")

            # High negative sentiment posts
            negative_posts = data[data["sentiment"] == "negative"].nlargest(
                5, "engagement_score"
            )

            if len(negative_posts) > 0:
                st.warning("⚡ High-engagement negative sentiment detected:")
                for idx, post in negative_posts.iterrows():
                    st.markdown(
                        f"""
                    <div style="background: #fff3cd; border: 1px solid #ffeaa7; border-radius: 5px; 
                                padding: 0.5rem; margin-bottom: 0.5rem;">
                        <strong>{post['platform']}</strong> | {post['location']} | 
                        Engagement: {format_number(post['engagement_score'])}<br>
                        <small>"{post['content'][:80]}..."</small>
                    </div>
                    """,
                        unsafe_allow_html=True,
                    )
            else:
                st.success("✅ No high-impact negative sentiment detected")

    def render_recent_posts(self, data):
        """Render recent posts table"""
        st.header("📋 Recent Activity")

        # Display options
        col1, col2, col3 = st.columns(3)
        with col1:
            show_count = st.selectbox("Show posts:", [10, 25, 50, 100], index=1)
        with col2:
            sentiment_filter = st.selectbox(
                "Filter by sentiment:", ["All"] + list(data["sentiment"].unique())
            )
        with col3:
            platform_filter = st.selectbox(
                "Filter by platform:", ["All"] + list(data["platform"].unique())
            )

        # Apply filters
        filtered_data = data.copy()
        if sentiment_filter != "All":
            filtered_data = filtered_data[
                filtered_data["sentiment"] == sentiment_filter
            ]
        if platform_filter != "All":
            filtered_data = filtered_data[filtered_data["platform"] == platform_filter]

        # Sort by timestamp (most recent first)
        filtered_data = filtered_data.sort_values("timestamp", ascending=False).head(
            show_count
        )

        # Display table
        display_data = filtered_data[
            [
                "timestamp",
                "platform",
                "content",
                "sentiment",
                "category",
                "location",
                "engagement_score",
            ]
        ].copy()

        # Format timestamp
        display_data["timestamp"] = pd.to_datetime(
            display_data["timestamp"]
        ).dt.strftime("%Y-%m-%d %H:%M")

        # Rename columns for display
        display_data.columns = [
            "Date & Time",
            "Platform",
            "Content",
            "Sentiment",
            "Category",
            "Location",
            "Engagement",
        ]

        st.dataframe(display_data, use_container_width=True, height=400)

        # Summary statistics for filtered data
        if len(filtered_data) > 0:
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Filtered Posts", len(filtered_data))
            with col2:
                avg_engagement = filtered_data["engagement_score"].mean()
                st.metric("Avg Engagement", f"{avg_engagement:.1f}")
            with col3:
                positive_pct = (filtered_data["sentiment"] == "positive").mean() * 100
                st.metric("Positive %", f"{positive_pct:.1f}%")
            with col4:
                recent_hours = 24
                recent_count = len(
                    filtered_data[
                        pd.to_datetime(filtered_data["timestamp"])
                        > datetime.now() - timedelta(hours=recent_hours)
                    ]
                )
                st.metric(f"Last {recent_hours}h", recent_count)

    def render_ai_recommendations(self, data):
        """Render AI-powered recommendations for PDRM"""
        st.header("🤖 AI-Powered Strategic Recommendations")

        try:
            # Try to import AI assistant
            from src.ai_assistant import get_ai_assistant

            ai_assistant = get_ai_assistant()

            # Get metadata from session state
            metadata = getattr(st.session_state, "data_metadata", {})

            col1, col2 = st.columns([3, 1])

            with col2:
                if st.button("🔄 Generate New Recommendations", type="secondary"):
                    with st.spinner("🤖 Generating AI recommendations..."):
                        recommendations = (
                            ai_assistant.generate_social_media_recommendations(
                                data, metadata
                            )
                        )
                        st.session_state.ai_recommendations = recommendations
                        st.rerun()

            with col1:
                st.markdown(
                    "**AI-powered strategic insights based on current social media data**"
                )

            # Show cached recommendations or generate new ones
            if (
                hasattr(st.session_state, "ai_recommendations")
                and st.session_state.ai_recommendations
            ):
                st.markdown(st.session_state.ai_recommendations)
            else:
                with st.spinner("🤖 Generating AI recommendations..."):
                    recommendations = (
                        ai_assistant.generate_social_media_recommendations(
                            data, metadata
                        )
                    )
                    st.session_state.ai_recommendations = recommendations
                    st.markdown(recommendations)

            # Quick action buttons
            st.markdown("### 🎯 Quick Actions")
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                if st.button(
                    "📊 Generate Full Report",
                    type="primary",
                    help="Generate comprehensive AI report",
                ):
                    st.session_state.show_report_modal = True
                    st.rerun()

            with col2:
                if st.button(
                    "⚠️ Crisis Analysis", help="Analyze negative sentiment spikes"
                ):
                    negative_posts = data[data["sentiment"] == "negative"].nlargest(
                        10, "engagement_score"
                    )
                    with st.expander("🚨 High-Impact Negative Posts"):
                        for _, post in negative_posts.iterrows():
                            st.markdown(
                                f"**{post['platform']}** | {post['location']} | Engagement: {post['engagement_score']}"
                            )
                            st.markdown(f"*{post['content'][:100]}...*")
                            st.markdown("---")

            with col3:
                if st.button("📈 Trend Analysis", help="Analyze current trends"):
                    # Show trending topics
                    with st.expander("📊 Current Trends"):
                        st.info(
                            "**Traffic Management** is the dominant topic in current discussions"
                        )
                        st.success(
                            "**Community Engagement** shows positive sentiment growth"
                        )
                        st.warning(
                            "**Response Time** concerns require immediate attention"
                        )

            with col4:
                if st.button("🎯 Action Plan", help="Get actionable recommendations"):
                    with st.expander("📋 Recommended Actions"):
                        st.markdown(
                            """
                        **Immediate Actions (24 hours):**
                        - Monitor high-engagement negative posts
                        - Prepare response to traffic-related complaints
                        - Engage with positive feedback
                        
                        **Short-term (1 week):**
                        - Implement response time improvements
                        - Launch community engagement campaign
                        - Address geographic hotspots
                        
                        **Long-term (1 month):**
                        - Develop comprehensive social media strategy
                        - Establish regular community feedback loops
                        - Implement sentiment monitoring systems
                        """
                        )

        except ImportError:
            st.warning(
                "🤖 AI Assistant not available. Install required dependencies to enable AI recommendations."
            )
            self.render_fallback_recommendations(data)
        except Exception as e:
            st.error(f"Error generating AI recommendations: {str(e)}")
            self.render_fallback_recommendations(data)

    def render_fallback_recommendations(self, data):
        """Fallback recommendations when AI is not available"""
        sentiment_dist = data["sentiment"].value_counts(normalize=True)
        negative_pct = sentiment_dist.get("negative", 0) * 100

        st.info("📊 **Basic Analytics Recommendations**")

        recommendations = []

        if negative_pct > 50:
            recommendations.append(
                "🚨 **High Priority:** Address negative sentiment - currently {:.1f}%".format(
                    negative_pct
                )
            )

        if "traffic_related" in data["category"].values:
            traffic_pct = (data["category"] == "traffic_related").mean() * 100
            recommendations.append(
                f"🚦 **Traffic Focus:** {traffic_pct:.1f}% of posts are traffic-related"
            )

        if "complaint" in data["category"].values:
            complaint_pct = (data["category"] == "complaint").mean() * 100
            recommendations.append(
                f"📢 **Service Improvement:** {complaint_pct:.1f}% of posts are complaints"
            )

        for rec in recommendations:
            st.markdown(f"- {rec}")

        st.markdown(
            """
        **Strategic Recommendations:**
        - Focus on traffic management communication
        - Improve response time messaging
        - Increase positive content sharing
        - Monitor regional activity hotspots
        """
        )
