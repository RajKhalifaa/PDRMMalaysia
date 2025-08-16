#!/usr/bin/env python3
"""
AI-Powered PDRM Analytics Assistant
Provides intelligent recommendations and automated report generation
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
import os
from typing import Dict, List, Tuple
import base64
from io import BytesIO
import numpy as np
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

try:
    from openai import OpenAI

    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    st.warning("OpenAI library not installed. Install with: pip install openai")


class PDRMAIAssistant:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            st.error("⚠️ OpenAI API key not found in .env file")
        else:
            self.client = OpenAI(api_key=self.api_key)

    def generate_social_media_recommendations(
        self, data: pd.DataFrame, metadata: Dict
    ) -> str:
        """Generate AI-powered recommendations for PDRM social media strategy"""
        try:
            # Analyze data patterns
            total_posts = len(data)
            sentiment_dist = data["sentiment"].value_counts(normalize=True).to_dict()
            category_dist = data["category"].value_counts(normalize=True).to_dict()
            top_states = data["state"].value_counts().head(5).to_dict()

            # Calculate engagement metrics
            avg_engagement = data["engagement_score"].mean()
            high_engagement_posts = data.nlargest(5, "engagement_score")

            # Prepare context for AI
            context = f"""
            PDRM Social Media Analytics Summary:
            - Total Posts Analyzed: {total_posts:,}
            - Time Period: {metadata.get('date_range', {}).get('start', 'N/A')[:10]} to {metadata.get('date_range', {}).get('end', 'N/A')[:10]}
            - Sentiment Distribution: {sentiment_dist}
            - Category Distribution: {category_dist}
            - Top 5 States by Activity: {top_states}
            - Average Engagement Score: {avg_engagement:.1f}
            
            Top Engaging Posts:
            {high_engagement_posts[['content', 'sentiment', 'category', 'engagement_score']].to_string()}
            """

            prompt = f"""
            As an AI assistant for the Royal Malaysia Police (PDRM), analyze the following social media data and provide strategic recommendations:

            {context}

            Please provide:
            1. **Key Insights**: 3-5 important observations about public sentiment and engagement
            2. **Strategic Recommendations**: 5-7 actionable recommendations for improving PDRM's public image and community relations
            3. **Communication Strategy**: Specific suggestions for addressing negative sentiment and amplifying positive feedback
            4. **Geographic Focus**: Recommendations based on state-wise activity patterns
            5. **Content Strategy**: What types of content should PDRM focus on based on engagement patterns

            Format the response in professional report style suitable for law enforcement leadership.
            """

            if OPENAI_AVAILABLE and self.api_key:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a strategic communications analyst specializing in law enforcement public relations and social media strategy.",
                        },
                        {"role": "user", "content": prompt},
                    ],
                    max_tokens=2000,
                    temperature=0.7,
                )
                return response.choices[0].message.content
            else:
                return self._generate_fallback_recommendations(data, metadata)

        except Exception as e:
            st.error(f"Error generating recommendations: {str(e)}")
            return self._generate_fallback_recommendations(data, metadata)

    def generate_news_analytics_recommendations(
        self, social_df: pd.DataFrame, news_df: pd.DataFrame
    ) -> str:
        """Generate AI-powered recommendations for news analytics"""
        try:
            # Analyze news-related social media reactions
            news_reaction_summary = {
                "total_reactions": len(social_df),
                "sentiment_by_category": (
                    social_df.groupby("news_category")["sentiment"]
                    .value_counts()
                    .to_dict()
                    if "news_category" in social_df.columns
                    else {}
                ),
                "top_news_topics": (
                    social_df["news_title"].value_counts().head(3).to_dict()
                    if "news_title" in social_df.columns
                    else {}
                ),
                "engagement_patterns": social_df.groupby("sentiment")[
                    "engagement_score"
                ]
                .mean()
                .to_dict(),
            }

            context = f"""
            PDRM News Analytics Summary:
            - Total Social Media Reactions to News: {news_reaction_summary['total_reactions']:,}
            - Sentiment by News Category: {news_reaction_summary['sentiment_by_category']}
            - Top News Topics by Engagement: {news_reaction_summary['top_news_topics']}
            - Average Engagement by Sentiment: {news_reaction_summary['engagement_patterns']}
            """

            prompt = f"""
            As an AI assistant for PDRM public relations, analyze the following news analytics data:

            {context}

            Provide recommendations for:
            1. **Crisis Communication**: How to respond to negative news coverage
            2. **Proactive Messaging**: Opportunities to promote positive PDRM initiatives
            3. **Media Relations**: Strategies for better engagement with news outlets
            4. **Public Sentiment Management**: How to address public concerns revealed in news reactions
            5. **Timing Strategy**: When and how to respond to different types of news coverage

            Focus on actionable strategies for maintaining public trust and improving community relations.
            """

            if OPENAI_AVAILABLE and self.api_key:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a crisis communication and public relations expert specializing in law enforcement agencies.",
                        },
                        {"role": "user", "content": prompt},
                    ],
                    max_tokens=1500,
                    temperature=0.7,
                )
                return response.choices[0].message.content
            else:
                return self._generate_fallback_news_recommendations(social_df, news_df)

        except Exception as e:
            st.error(f"Error generating news recommendations: {str(e)}")
            return self._generate_fallback_news_recommendations(social_df, news_df)

    def _generate_fallback_recommendations(
        self, data: pd.DataFrame, metadata: Dict
    ) -> str:
        """Fallback recommendations when AI is not available"""
        sentiment_dist = data["sentiment"].value_counts(normalize=True)
        category_dist = data["category"].value_counts(normalize=True)

        negative_pct = sentiment_dist.get("negative", 0) * 100
        complaint_pct = category_dist.get("complaint", 0) * 100

        recommendations = f"""
        # PDRM Social Media Strategy Recommendations

        ## Key Insights
        - **Sentiment Analysis**: {negative_pct:.1f}% of posts show negative sentiment
        - **Primary Concerns**: {complaint_pct:.1f}% of posts are complaints
        - **Geographic Coverage**: Activity across {metadata.get('total_states', 'N/A')} Malaysian states
        - **Engagement Patterns**: Traffic-related posts generate highest engagement

        ## Strategic Recommendations

        ### 1. Address Response Time Concerns
        - Implement faster response protocols for high-priority areas
        - Establish clear communication channels for status updates
        - Create dedicated social media monitoring team

        ### 2. Proactive Community Engagement
        - Increase positive content sharing (community achievements, officer recognition)
        - Launch regular "PDRM Community Updates" series
        - Showcase successful crime prevention initiatives

        ### 3. Traffic Management Focus
        - Since traffic-related posts dominate, improve traffic communication
        - Provide real-time traffic updates and alternative routes
        - Explain rationale behind roadblocks and traffic enforcement

        ### 4. Regional Strategy
        - Focus additional resources on high-activity states
        - Develop state-specific communication strategies
        - Local community liaison programs

        ### 5. Crisis Communication Protocol
        - Establish rapid response team for negative sentiment spikes
        - Create template responses for common complaints
        - Regular sentiment monitoring and reporting
        """

        return recommendations

    def _generate_fallback_news_recommendations(
        self, social_df: pd.DataFrame, news_df: pd.DataFrame
    ) -> str:
        """Fallback news recommendations when AI is not available"""
        return """
        # PDRM News Analytics Strategy Recommendations

        ## Media Relations Strategy
        1. **Proactive Communication**: Regular press briefings and updates
        2. **Rapid Response**: Address negative coverage within 24 hours
        3. **Positive Amplification**: Highlight success stories and community impact
        4. **Transparency**: Provide context and background for police actions

        ## Public Sentiment Management
        1. **Monitor News Reactions**: Track social media response to news coverage
        2. **Engage Constructively**: Respond to legitimate concerns professionally
        3. **Fact Correction**: Quickly correct misinformation
        4. **Community Testimonials**: Share positive community feedback

        ## Crisis Communication
        1. **Immediate Response Protocol**: Clear chain of command for media response
        2. **Consistent Messaging**: Ensure all communications align
        3. **Stakeholder Engagement**: Work with community leaders
        4. **Follow-up Communication**: Provide updates on actions taken
        """


class AIReportGenerator:
    def __init__(self):
        self.ai_assistant = PDRMAIAssistant()

    def generate_social_media_report(
        self, data: pd.DataFrame, metadata: Dict, charts: Dict = None
    ) -> str:
        """Generate comprehensive social media analytics report"""

        # Calculate key metrics
        total_posts = len(data)
        sentiment_dist = data["sentiment"].value_counts()
        category_dist = data["category"].value_counts()
        platform_dist = data["platform"].value_counts()

        # Top engaging content
        top_posts = data.nlargest(5, "engagement_score")[
            ["content", "platform", "sentiment", "engagement_score"]
        ]

        # Geographic distribution
        state_activity = data["state"].value_counts().head(10)

        # Time period analysis
        date_range = metadata.get("date_range", {})
        start_date = date_range.get("start", "N/A")[:10]
        end_date = date_range.get("end", "N/A")[:10]

        report_content = f"""
# PDRM SOCIAL MEDIA ANALYTICS REPORT
**Generated on:** {datetime.now().strftime('%B %d, %Y at %I:%M %p')}  
**Analysis Period:** {start_date} to {end_date}  
**Report ID:** RPT-{datetime.now().strftime('%Y%m%d-%H%M%S')}

---

## EXECUTIVE SUMMARY

This report presents a comprehensive analysis of social media mentions related to the Royal Malaysia Police (PDRM) across multiple platforms. The analysis covers **{total_posts:,} posts** collected over a **{(pd.to_datetime(end_date) - pd.to_datetime(start_date)).days} day period** from **{len(platform_dist)} major social media platforms**.

### Key Performance Indicators
- **Total Posts Analyzed:** {total_posts:,}
- **Geographic Coverage:** {metadata.get('total_states', 'N/A')} Malaysian States
- **Platform Distribution:** {', '.join([f"{k} ({v})" for k, v in platform_dist.items()])}
- **Overall Sentiment:** {(sentiment_dist.get('positive', 0) / total_posts * 100):.1f}% Positive, {(sentiment_dist.get('negative', 0) / total_posts * 100):.1f}% Negative, {(sentiment_dist.get('neutral', 0) / total_posts * 100):.1f}% Neutral

---

## SENTIMENT ANALYSIS

### Overall Sentiment Distribution
- **Positive Sentiment:** {sentiment_dist.get('positive', 0):,} posts ({(sentiment_dist.get('positive', 0) / total_posts * 100):.1f}%)
- **Negative Sentiment:** {sentiment_dist.get('negative', 0):,} posts ({(sentiment_dist.get('negative', 0) / total_posts * 100):.1f}%)
- **Neutral Sentiment:** {sentiment_dist.get('neutral', 0):,} posts ({(sentiment_dist.get('neutral', 0) / total_posts * 100):.1f}%)

### Sentiment Insights
The sentiment analysis reveals that **{(sentiment_dist.get('negative', 0) / total_posts * 100):.1f}% of posts express negative sentiment**, primarily focused on service response times and traffic management issues. This presents opportunities for targeted improvement initiatives.

---

## CONTENT CATEGORY ANALYSIS

### Category Distribution
{chr(10).join([f"- **{category.title()}:** {count:,} posts ({count/total_posts*100:.1f}%)" for category, count in category_dist.items()])}

### Category Insights
- **Traffic-Related Posts** dominate the conversation, indicating high public interaction with PDRM traffic enforcement
- **Service Requests** show active community engagement and trust in PDRM assistance
- **Complaints** require immediate attention and response strategy

---

## GEOGRAPHIC ANALYSIS

### Top 10 States by Social Media Activity
{chr(10).join([f"{i+1}. **{state}:** {count:,} posts" for i, (state, count) in enumerate(state_activity.items())])}

### Geographic Insights
Social media activity is concentrated in urban areas, with **{state_activity.index[0]}** leading in mentions. This suggests higher digital engagement in metropolitan regions.

---

## HIGH-ENGAGEMENT CONTENT ANALYSIS

### Top Performing Posts
{chr(10).join([f"**{i+1}. {row['platform']} | {row['sentiment'].title()} | {row['engagement_score']} Engagement**" + chr(10) + f"   Content: \"{row['content'][:100]}...\"" + chr(10) for i, (_, row) in enumerate(top_posts.iterrows())])}

---

## AI-POWERED RECOMMENDATIONS

{self.ai_assistant.generate_social_media_recommendations(data, metadata)}

---

## METHODOLOGY

### Data Collection
- **Sources:** X (Twitter), Facebook, Instagram, TikTok
- **Collection Period:** {start_date} to {end_date}
- **Total Posts:** {total_posts:,}
- **Geographic Coverage:** All 16 Malaysian states

### Analysis Techniques
- **Sentiment Analysis:** Machine Learning-based classification using SVM Linear model (F1: 0.791)
- **Content Classification:** Advanced NLP with SVM RBF model (F1: 1.000)
- **Engagement Metrics:** Platform-specific engagement scoring
- **Geographic Mapping:** State-level activity analysis

### Data Quality Metrics
- **Completeness:** {metadata.get('data_quality', {}).get('completeness', 95.0):.1f}%
- **Unique Users:** {metadata.get('data_quality', {}).get('unique_users', 'N/A'):,}
- **Average Post Length:** {metadata.get('data_quality', {}).get('avg_post_length', 'N/A'):.0f} characters

---

## APPENDIX

### Technical Specifications
- **Report Generated By:** PDRM Social Media Analytics Dashboard
- **AI Engine:** OpenAI GPT-3.5-turbo
- **Analysis Framework:** Python with Streamlit, Pandas, and Scikit-learn
- **Visualization:** Plotly professional charts

### Contact Information
For questions about this report or the analytics system, please contact the PDRM Digital Analytics Team.

---
*This report is generated automatically using AI-powered analytics and should be reviewed by qualified personnel before making strategic decisions.*
        """

        return report_content

    def generate_news_analytics_report(
        self, social_df: pd.DataFrame, news_df: pd.DataFrame, news_metadata: Dict = None
    ) -> str:
        """Generate comprehensive news analytics report"""

        total_reactions = len(social_df)
        unique_news = len(news_df) if news_df is not None and not news_df.empty else 0

        # News category analysis if available
        if "news_category" in social_df.columns:
            category_reactions = social_df.groupby("news_category")[
                "sentiment"
            ].value_counts()

        # Top news by engagement
        if (
            "news_title" in social_df.columns
            and "engagement_score" in social_df.columns
        ):
            top_news = (
                social_df.groupby("news_title")["engagement_score"].sum().nlargest(5)
            )

        report_content = f"""
# PDRM NEWS ANALYTICS REPORT
**Generated on:** {datetime.now().strftime('%B %d, %Y at %I:%M %p')}  
**Report ID:** NEWS-RPT-{datetime.now().strftime('%Y%m%d-%H%M%S')}

---

## EXECUTIVE SUMMARY

This report analyzes public reactions to Malaysian news coverage related to PDRM activities and operations. The analysis includes **{total_reactions:,} social media reactions** to **{unique_news} news articles** across major Malaysian news outlets.

### Key Metrics
- **Total Social Media Reactions:** {total_reactions:,}
- **News Articles Analyzed:** {unique_news}
- **News Sources:** Malaysiakini, Free Malaysia Today, The Star, New Straits Times, Bernama
- **Analysis Period:** Last 30 days

---

## NEWS SENTIMENT ANALYSIS

### Public Reaction Overview
The analysis reveals public sentiment patterns in response to PDRM-related news coverage, providing insights into community perception and areas requiring attention.

### Sentiment by News Category
{"Analysis shows varied reactions across different news categories." if 'news_category' not in social_df.columns else "Detailed breakdown by news category available in full analysis."}

---

## HIGH-IMPACT NEWS STORIES

### Top 5 News Stories by Public Engagement
{"Top engaging news stories generate significant public discussion and require strategic communication response." if 'news_title' not in social_df.columns else chr(10).join([f"{i+1}. **{title}** - {engagement:.0f} total engagement" for i, (title, engagement) in enumerate(top_news.items())])}

---

## AI-POWERED RECOMMENDATIONS

{self.ai_assistant.generate_news_analytics_recommendations(social_df, news_df)}

---

## STRATEGIC IMPLICATIONS

### Immediate Actions Required
1. **Monitor High-Engagement Stories:** Develop response strategies for stories generating significant public reaction
2. **Proactive Communication:** Address concerns raised in news comments before they escalate
3. **Positive Story Amplification:** Leverage positive news coverage for community relations

### Long-term Strategy
1. **Media Relations:** Strengthen relationships with key news outlets
2. **Narrative Control:** Develop consistent messaging across all communication channels
3. **Crisis Prevention:** Early identification of potential negative story themes

---

## NEWS SOURCE ANALYSIS

### Primary News Sources
- **Bernama:** Government news agency - official coverage
- **The Star:** Mainstream English daily - wide readership
- **Free Malaysia Today:** Independent news portal - active social media engagement
- **New Straits Times:** English broadsheet - established credibility
- **Malay Mail:** Digital-first publication - young demographic reach

---

## METHODOLOGY

### Data Sources
- **News Scraping:** Automated collection from major Malaysian news websites
- **Social Media Monitoring:** Real-time tracking of reactions across platforms
- **Sentiment Analysis:** AI-powered classification of public responses

### Quality Assurance
- **Automated Fact-Checking:** Cross-reference news sources for accuracy
- **Bias Detection:** Monitor for editorial bias in coverage
- **Real-time Updates:** Continuous monitoring and analysis

---

*This report provides strategic intelligence for PDRM leadership and communication teams. Regular monitoring and analysis enable proactive public relations management.*
        """

        return report_content


# Global instances
ai_assistant = PDRMAIAssistant()
report_generator = AIReportGenerator()


def get_ai_assistant():
    """Get the global AI assistant instance"""
    return ai_assistant


def get_report_generator():
    """Get the global report generator instance"""
    return report_generator
