import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime, timedelta
from utils import format_number, calculate_engagement_rate

class DashboardComponents:
    def __init__(self):
        self.color_scheme = {
            'primary': '#1f4e79',
            'secondary': '#2d5aa0',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'info': '#17a2b8',
            'light': '#f8f9fa',
            'dark': '#343a40'
        }
        
        # Professional color palettes
        self.sentiment_colors = {
            'positive': '#28a745',
            'neutral': '#6c757d', 
            'negative': '#dc3545'
        }
        
        self.platform_colors = {
            'Instagram': '#E4405F',
            'X': '#1DA1F2',
            'TikTok': '#000000',
            'Facebook': '#1877F2'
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
        """Render key performance indicators"""
        st.header("🎯 Key Performance Indicators")
        
        # Calculate metrics
        total_posts = len(data)
        total_engagement = data['engagement_score'].sum()
        avg_engagement = data['engagement_score'].mean()
        
        # Sentiment distribution
        sentiment_counts = data['sentiment'].value_counts()
        positive_pct = (sentiment_counts.get('positive', 0) / total_posts) * 100
        negative_pct = (sentiment_counts.get('negative', 0) / total_posts) * 100
        
        # Platform count
        platform_count = data['platform'].nunique()
        
        # Time period
        date_range = pd.to_datetime(data['timestamp'])
        days_analyzed = (date_range.max() - date_range.min()).days + 1
        
        # Display metrics in columns
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Total Mentions",
                value=format_number(total_posts),
                delta=f"+{total_posts//days_analyzed}/day" if days_analyzed > 0 else None
            )
        
        with col2:
            st.metric(
                label="Positive Sentiment",
                value=f"{positive_pct:.1f}%",
                delta=f"{positive_pct - negative_pct:+.1f}% vs negative"
            )
        
        with col3:
            st.metric(
                label="Total Engagement",
                value=format_number(total_engagement),
                delta=f"Avg: {format_number(avg_engagement)}"
            )
        
        with col4:
            st.metric(
                label="Active Platforms",
                value=platform_count,
                delta=f"{days_analyzed} days analyzed"
            )

    def render_sentiment_distribution(self, data):
        """Render sentiment distribution chart"""
        st.subheader("📈 Sentiment Distribution")
        
        sentiment_counts = data['sentiment'].value_counts()
        
        fig = go.Figure(data=[
            go.Pie(
                labels=sentiment_counts.index,
                values=sentiment_counts.values,
                hole=0.4,
                marker_colors=[self.sentiment_colors[label] for label in sentiment_counts.index],
                textinfo='label+percent',
                textfont_size=12,
                showlegend=True
            )
        ])
        
        fig.update_layout(
            title="Overall Sentiment Distribution",
            font=dict(size=10),
            height=350,
            margin=dict(t=50, b=10, l=10, r=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)

    def render_platform_breakdown(self, data):
        """Render platform breakdown chart"""
        st.subheader("📱 Platform Analysis")
        
        platform_data = data.groupby('platform').agg({
            'post_id': 'count',
            'engagement_score': 'mean'
        }).round(1)
        
        platform_data.columns = ['Posts', 'Avg Engagement']
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Posts by Platform', 'Average Engagement'),
            specs=[[{'type': 'bar'}, {'type': 'bar'}]]
        )
        
        # Posts count
        fig.add_trace(
            go.Bar(
                x=platform_data.index,
                y=platform_data['Posts'],
                name='Posts',
                marker_color=[self.platform_colors.get(platform, '#6c757d') 
                            for platform in platform_data.index],
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Average engagement
        fig.add_trace(
            go.Bar(
                x=platform_data.index,
                y=platform_data['Avg Engagement'],
                name='Avg Engagement',
                marker_color=[self.platform_colors.get(platform, '#6c757d') 
                            for platform in platform_data.index],
                showlegend=False
            ),
            row=1, col=2
        )
        
        fig.update_layout(
            height=350,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(size=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)

    def render_timeline_chart(self, data):
        """Render timeline analysis chart"""
        st.subheader("📅 Timeline Analysis")
        
        # Prepare timeline data
        data_copy = data.copy()
        data_copy['date'] = pd.to_datetime(data_copy['timestamp']).dt.date
        
        # Daily sentiment counts
        timeline_data = data_copy.groupby(['date', 'sentiment']).size().unstack(fill_value=0)
        
        fig = go.Figure()
        
        for sentiment in ['positive', 'neutral', 'negative']:
            if sentiment in timeline_data.columns:
                fig.add_trace(
                    go.Scatter(
                        x=timeline_data.index,
                        y=timeline_data[sentiment],
                        mode='lines+markers',
                        name=sentiment.title(),
                        line=dict(color=self.sentiment_colors[sentiment]),
                        marker=dict(size=6)
                    )
                )
        
        fig.update_layout(
            title="Daily Sentiment Trends",
            xaxis_title="Date",
            yaxis_title="Number of Posts",
            height=350,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(size=10),
            hovermode='x unified'
        )
        
        st.plotly_chart(fig, use_container_width=True)

    def render_category_analysis(self, data):
        """Render content category analysis"""
        st.subheader("🏷️ Content Categories")
        
        category_sentiment = data.groupby(['category', 'sentiment']).size().unstack(fill_value=0)
        
        fig = go.Figure()
        
        for sentiment in ['positive', 'neutral', 'negative']:
            if sentiment in category_sentiment.columns:
                fig.add_trace(
                    go.Bar(
                        name=sentiment.title(),
                        x=category_sentiment.index,
                        y=category_sentiment[sentiment],
                        marker_color=self.sentiment_colors[sentiment]
                    )
                )
        
        fig.update_layout(
            title="Content Categories by Sentiment",
            xaxis_title="Category",
            yaxis_title="Number of Posts",
            barmode='stack',
            height=350,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(size=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)

    def render_engagement_analysis(self, data):
        """Render engagement analysis chart"""
        st.subheader("💬 Engagement Analysis")
        
        # Platform vs Sentiment engagement
        engagement_data = data.groupby(['platform', 'sentiment'])['engagement_score'].mean().unstack(fill_value=0)
        
        fig = go.Figure()
        
        for sentiment in ['positive', 'neutral', 'negative']:
            if sentiment in engagement_data.columns:
                fig.add_trace(
                    go.Bar(
                        name=sentiment.title(),
                        x=engagement_data.index,
                        y=engagement_data[sentiment],
                        marker_color=self.sentiment_colors[sentiment]
                    )
                )
        
        fig.update_layout(
            title="Average Engagement by Platform & Sentiment",
            xaxis_title="Platform",
            yaxis_title="Average Engagement Score",
            barmode='group',
            height=350,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(size=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)

    def render_location_analysis(self, data):
        """Render geographic analysis"""
        st.subheader("🗺️ Geographic Distribution")
        
        location_data = data.groupby('location').agg({
            'post_id': 'count',
            'engagement_score': 'mean'
        }).sort_values('post_id', ascending=False).head(10)
        
        location_data.columns = ['Posts', 'Avg Engagement']
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Top Locations by Posts', 'Average Engagement by Location'),
            vertical_spacing=0.15
        )
        
        # Posts by location
        fig.add_trace(
            go.Bar(
                x=location_data.index,
                y=location_data['Posts'],
                name='Posts',
                marker_color=self.color_scheme['primary'],
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Engagement by location
        fig.add_trace(
            go.Bar(
                x=location_data.index,
                y=location_data['Avg Engagement'],
                name='Avg Engagement',
                marker_color=self.color_scheme['info'],
                showlegend=False
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            height=400,
            margin=dict(t=50, b=10, l=10, r=10),
            font=dict(size=10)
        )
        
        fig.update_xaxes(tickangle=45)
        
        st.plotly_chart(fig, use_container_width=True)

    def render_trending_analysis(self, data):
        """Render trending topics and insights"""
        st.header("🔥 Trending Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Top Engaged Posts")
            top_posts = data.nlargest(5, 'engagement_score')[
                ['platform', 'content', 'engagement_score', 'sentiment']
            ]
            
            for idx, post in top_posts.iterrows():
                with st.container():
                    sentiment_color = self.sentiment_colors[post['sentiment']]
                    st.markdown(f"""
                    <div style="border-left: 4px solid {sentiment_color}; padding-left: 1rem; margin-bottom: 1rem;">
                        <strong>{post['platform']}</strong> | Engagement: {format_number(post['engagement_score'])} | 
                        <span style="color: {sentiment_color};">{post['sentiment'].title()}</span><br>
                        <em>"{post['content'][:100]}..."</em>
                    </div>
                    """, unsafe_allow_html=True)
        
        with col2:
            st.subheader("⚠️ Sentiment Alerts")
            
            # High negative sentiment posts
            negative_posts = data[data['sentiment'] == 'negative'].nlargest(5, 'engagement_score')
            
            if len(negative_posts) > 0:
                st.warning("⚡ High-engagement negative sentiment detected:")
                for idx, post in negative_posts.iterrows():
                    st.markdown(f"""
                    <div style="background: #fff3cd; border: 1px solid #ffeaa7; border-radius: 5px; 
                                padding: 0.5rem; margin-bottom: 0.5rem;">
                        <strong>{post['platform']}</strong> | {post['location']} | 
                        Engagement: {format_number(post['engagement_score'])}<br>
                        <small>"{post['content'][:80]}..."</small>
                    </div>
                    """, unsafe_allow_html=True)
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
            sentiment_filter = st.selectbox("Filter by sentiment:", 
                                          ['All'] + list(data['sentiment'].unique()))
        with col3:
            platform_filter = st.selectbox("Filter by platform:", 
                                         ['All'] + list(data['platform'].unique()))
        
        # Apply filters
        filtered_data = data.copy()
        if sentiment_filter != 'All':
            filtered_data = filtered_data[filtered_data['sentiment'] == sentiment_filter]
        if platform_filter != 'All':
            filtered_data = filtered_data[filtered_data['platform'] == platform_filter]
        
        # Sort by timestamp (most recent first)
        filtered_data = filtered_data.sort_values('timestamp', ascending=False).head(show_count)
        
        # Display table
        display_data = filtered_data[[
            'timestamp', 'platform', 'content', 'sentiment', 'category', 
            'location', 'engagement_score'
        ]].copy()
        
        # Format timestamp
        display_data['timestamp'] = pd.to_datetime(display_data['timestamp']).dt.strftime('%Y-%m-%d %H:%M')
        
        # Rename columns for display
        display_data.columns = [
            'Date & Time', 'Platform', 'Content', 'Sentiment', 
            'Category', 'Location', 'Engagement'
        ]
        
        st.dataframe(
            display_data,
            use_container_width=True,
            height=400
        )
        
        # Summary statistics for filtered data
        if len(filtered_data) > 0:
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Filtered Posts", len(filtered_data))
            with col2:
                avg_engagement = filtered_data['engagement_score'].mean()
                st.metric("Avg Engagement", f"{avg_engagement:.1f}")
            with col3:
                positive_pct = (filtered_data['sentiment'] == 'positive').mean() * 100
                st.metric("Positive %", f"{positive_pct:.1f}%")
            with col4:
                recent_hours = 24
                recent_count = len(filtered_data[
                    pd.to_datetime(filtered_data['timestamp']) > 
                    datetime.now() - timedelta(hours=recent_hours)
                ])
                st.metric(f"Last {recent_hours}h", recent_count)
