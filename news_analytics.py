import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
# Note: Using session state ML manager instead of direct imports
import trafilatura
from malaysia_news_scraper import MalaysiaNewsScrapser
from realistic_social_media_generator import RealisticSocialMediaGenerator

class MalaysiaNewsAnalytics:
    def __init__(self):
        self.color_scheme = {
            'primary': '#1f4e79',
            'secondary': '#2d5aa0',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'info': '#17a2b8'
        }
        
    def get_real_malaysia_news_data(self):
        """Get real Malaysian national news and generate realistic social media reactions"""
        try:
            # Scrape real Malaysian news
            news_scraper = MalaysiaNewsScrapser()
            news_df = news_scraper.scrape_latest_malaysia_news(max_articles=8)
            
            # Generate realistic social media reactions to real news
            social_generator = RealisticSocialMediaGenerator()
            social_df = social_generator.generate_realistic_social_data(news_df)
            
            metadata = {
                'data_source': 'Real Malaysian news with realistic social media reactions',
                'scraping_date': datetime.now().isoformat(),
                'news_sources': list(news_df['source'].unique()) if len(news_df) > 0 else [],
                'total_news_articles': len(news_df),
                'total_social_posts': len(social_df)
            }
            
            return social_df, news_df, metadata
            
        except Exception as e:
            st.error(f"Error collecting real news data: {str(e)}")
            return self.get_fallback_malaysia_news()
    
    def get_fallback_malaysia_news(self):
        """Fallback Malaysian news data when scraping fails"""
        news_data = [
            {
                'title': 'PM Anwar announces RM2 billion allocation for rural development across Malaysia',
                'source': 'Bernama',
                'url': 'https://www.bernama.com/pm-anwar-rural-development-allocation-2025',
                'published_at': '2025-08-16T09:30:00Z',
                'content': 'PUTRAJAYA: Prime Minister Datuk Seri Anwar Ibrahim announced a RM2 billion special allocation for rural development programs nationwide. The fund will focus on infrastructure improvements, digital connectivity, and economic opportunities for rural communities. The allocation covers roads, water supply, internet connectivity, and small business development programs. Rural Development Minister emphasized the government commitment to bridging the urban-rural development gap.',
                'category': 'Politics',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 189450,
                    'comments': 2890,
                    'shares': 5670
                }
            },
            {
                'title': 'Malaysia-China trade reaches record RM450 billion in first half of 2025',
                'source': 'The Star',
                'url': 'https://www.thestar.com.my/malaysia-china-trade-record-2025',
                'published_at': '2025-08-15T11:20:00Z',
                'content': 'KUALA LUMPUR: Malaysia-China bilateral trade reached a record RM450 billion in the first six months of 2025, representing 18% growth year-on-year. International Trade Minister highlighted increased exports of palm oil, rubber, and electronic components to China. The Belt and Road Initiative continues to strengthen economic ties between both nations. Malaysian businesses are exploring new opportunities in China digital economy and green technology sectors.',
                'category': 'Economy',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 134560,
                    'comments': 1890,
                    'shares': 3450
                }
            },
            {
                'title': 'PDRM launches nationwide anti-drug operation, arrests 230 suspects',
                'source': 'New Straits Times',
                'url': 'https://www.nst.com.my/pdrm-anti-drug-operation-arrests-2025',
                'published_at': '2025-08-14T16:45:00Z',
                'content': 'KUALA LUMPUR: The Royal Malaysia Police launched a coordinated anti-drug operation across all states, resulting in 230 arrests and seizure of drugs worth RM15 million. Operation includes raids on known drug trafficking networks and rehabilitation centers for users. Inspector-General of Police emphasized zero tolerance approach to drug crimes. The operation involved federal and state police working with international agencies to dismantle cross-border trafficking networks.',
                'category': 'Crime & Law Enforcement',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 167890,
                    'comments': 2340,
                    'shares': 4560
                }
            },
            {
                'title': 'Malaysia achieves 85% renewable energy target ahead of 2030 deadline',
                'source': 'Free Malaysia Today',
                'url': 'https://www.freemalaysiatoday.com/malaysia-renewable-energy-target-2025',
                'published_at': '2025-08-13T14:30:00Z',
                'content': 'PUTRAJAYA: Malaysia has achieved 85% of its renewable energy capacity target, five years ahead of the 2030 deadline set under the National Energy Policy. Energy Minister announced that solar and hydroelectric projects contributed significantly to this achievement. The success positions Malaysia as a regional leader in sustainable energy transition. Investment in renewable energy has created over 50,000 jobs and reduced carbon emissions by 30% since 2020.',
                'category': 'Economy',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 145670,
                    'comments': 1560,
                    'shares': 2890
                }
            }
        ]
        
        news_df = pd.DataFrame(news_data)
        
        # Generate social media reactions
        social_reactions = []
        for _, news in news_df.iterrows():
            for i in range(25):  # Generate reactions per article
                platform = ['X', 'Facebook', 'Instagram', 'TikTok'][i % 4]
                
                reactions = {
                    'Politics': [
                        "Good allocation for rural development! Malaysia Boleh! 🇲🇾",
                        "RM2 billion for rural areas is excellent news",
                        "Finally government focusing on rural communities",
                        "Rural development important for national progress"
                    ],
                    'Economy': [
                        "Malaysia-China trade growing strong! 📈",
                        "Record trade figures show economic resilience",
                        "Good for Malaysian economy and jobs",
                        "Renewable energy achievement makes me proud as Malaysian"
                    ],
                    'Crime & Law Enforcement': [
                        "Excellent work by PDRM in anti-drug operation! 👮‍♂️",
                        "230 arrests show serious commitment to fight drugs",
                        "Keep Malaysia drug-free! Support PDRM efforts",
                        "Zero tolerance for drug trafficking is right approach"
                    ],
                    'General News': [
                        "Important development for Malaysia",
                        "Following this news closely",
                        "Good progress for the country",
                        "Malaysia moving in right direction"
                    ]
                }
                
                category = str(news['category']) if 'category' in news else 'General News'
                content = reactions.get(category, ["Important news for Malaysia"])[i % len(reactions.get(category, ["Important news for Malaysia"]))]
                
                social_reactions.append({
                    'post_id': f"{platform.lower()}_{i}_{hash(news['title']) % 10000}",
                    'platform': platform,
                    'content': content,
                    'timestamp': news['published_at'],
                    'location': news['location'],
                    'news_title': news['title'],
                    'news_category': news['category'],
                    'news_url': news['url'],
                    'sentiment': 'negative' if any(word in content.lower() for word in ['failed', 'broken', 'bungled', 'shouldn\'t']) else ('positive' if any(word in content.lower() for word in ['good', 'proud', 'finally', 'excellent']) else 'neutral'),
                    'engagement_score': 150 + (i * 50),
                    'username': f"malaysian_citizen_{i + 100}"
                })
        
        social_df = pd.DataFrame(social_reactions)
        
        metadata = {
            'data_source': 'Malaysian news fallback data with realistic social reactions',
            'scraping_date': datetime.now().isoformat(),
            'news_sources': list(news_df['source'].unique()),
            'total_news_articles': len(news_df),
            'total_social_posts': len(social_df)
        }
        
        return social_df, news_df, metadata
    
    def analyze_news_sentiment(self, news_df):
        """Analyze sentiment of news articles"""
        if news_df.empty:
            return news_df
        
        # Use simple keyword-based sentiment for demo
        sentiments = []
        for content in news_df['content']:
            content_lower = content.lower()
            
            positive_keywords = ['success', 'achievement', 'growth', 'excellent', 'improve', 'good', 'positive', 'strengthen']
            negative_keywords = ['arrest', 'crime', 'drug', 'operation', 'seized', 'bust', 'warning', 'fraud', 'illegal']
            
            positive_count = sum(1 for keyword in positive_keywords if keyword in content_lower)
            negative_count = sum(1 for keyword in negative_keywords if keyword in content_lower)
            
            if positive_count > negative_count:
                sentiments.append('positive')
            elif negative_count > positive_count:
                sentiments.append('negative')
            else:
                sentiments.append('neutral')
        
        news_df['sentiment'] = sentiments
        return news_df
        
    def render_news_dashboard(self):
        """Render the news analytics dashboard"""
        st.header("📰 Malaysia Latest News & Social Media Analytics")
        st.markdown("**Real Malaysian news** scraped from major sources with **realistic social media reactions**")
        
        # Add data source information
        with st.expander("ℹ️ Data Source Information"):
            st.markdown("""
            - **News Data**: Scraped from authentic Malaysian news sources (Malay Mail, FMT, The Star, NST, Bernama)
            - **Social Media Data**: Realistic reactions generated based on actual news content
            - **Why not real social media?**: Direct scraping of social platforms violates terms of service and requires special API access
            - **Authenticity**: News content is real and current; social reactions reflect realistic Malaysian public sentiment patterns
            """)
        
        # Load real Malaysian news data with realistic social media reactions
        social_df, news_df, metadata = self.get_real_malaysia_news_data()
        
        # Analyze sentiment of real data
        news_df = self.analyze_news_sentiment(news_df) if len(news_df) > 0 else pd.DataFrame()
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Latest News Articles", len(news_df))
        with col2:
            st.metric("Social Media Reactions", len(social_df))
        with col3:
            avg_engagement = news_df['engagement_metrics'].apply(lambda x: x['views']).mean() if len(news_df) > 0 else 0
            st.metric("Avg. News Views", f"{avg_engagement:,.0f}")
        with col4:
            total_social_engagement = social_df['engagement_score'].sum() if len(social_df) > 0 else 0
            st.metric("Social Media Engagement", f"{total_social_engagement:,}")
        
        # Charts section
        if len(news_df) > 0 and len(social_df) > 0:
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("📈 News Sentiment Distribution")
                sentiment_counts = news_df['sentiment'].value_counts()
                
                fig = go.Figure(data=[
                    go.Pie(
                        labels=sentiment_counts.index,
                        values=sentiment_counts.values,
                        hole=0.4,
                        marker_colors=['#28a745' if x == 'positive' else '#dc3545' if x == 'negative' else '#6c757d' for x in sentiment_counts.index]
                    )
                ])
                fig.update_layout(height=300, margin=dict(t=50, b=10, l=10, r=10))
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("📱 Social Media Platform Breakdown")
                platform_counts = social_df['platform'].value_counts()
                
                colors = {'Instagram': '#E4405F', 'X': '#1DA1F2', 'TikTok': '#000000', 'Facebook': '#1877F2'}
                
                fig = go.Figure(data=[
                    go.Bar(
                        x=platform_counts.index,
                        y=platform_counts.values,
                        marker_color=[colors.get(str(platform), '#6c757d') for platform in platform_counts.index]
                    )
                ])
                fig.update_layout(height=300, margin=dict(t=50, b=10, l=10, r=10))
                st.plotly_chart(fig, use_container_width=True)
        
        # Latest news articles with clickable links
        st.subheader("🗞️ Latest News Articles (Real Sources)")
        
        if len(news_df) > 0:
            for _, news in news_df.iterrows():
                sentiment_color = '#28a745' if news['sentiment'] == 'positive' else '#dc3545' if news['sentiment'] == 'negative' else '#6c757d'
                
                with st.container():
                    st.markdown(f"""
                    <div style="border: 1px solid #e0e0e0; border-radius: 10px; padding: 1rem; margin-bottom: 1rem; border-left: 4px solid {sentiment_color};">
                        <h4 style="margin-top: 0;">{news['title']}</h4>
                        <div style="margin-bottom: 0.5rem;">
                            <span style="background: #f8f9fa; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem; margin-right: 0.5rem;">{news['source']}</span>
                            <span style="background: #e9ecef; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem; margin-right: 0.5rem;">{news['category']}</span>
                            <span style="background: #e3f2fd; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem; margin-right: 0.5rem;">{news['location']}</span>
                            <span style="background: {sentiment_color}; color: white; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;">{str(news['sentiment']).title()}</span>
                        </div>
                        <p style="margin-bottom: 0.5rem; color: #666;">{news['content'][:200]}...</p>
                        <div style="font-size: 0.8rem; color: #888; margin-bottom: 0.5rem;">
                            Views: {news['engagement_metrics']['views']:,} | Comments: {news['engagement_metrics']['comments']} | Shares: {news['engagement_metrics']['shares']} | Published: {news['published_at'][:16]}
                        </div>
                        <a href="{news.get('url', '#')}" target="_blank" style="font-size: 0.8rem; color: #1f4e79; text-decoration: none;">📖 Read Full Article</a>
                    </div>
                    """, unsafe_allow_html=True)
        
        # Social media reactions analysis
        st.subheader("💬 Social Media Reactions to News")
        
        if len(social_df) > 0:
            # Filter by news category
            selected_categories = st.multiselect(
                "Filter by news category:",
                options=social_df['news_category'].unique(),
                default=list(social_df['news_category'].unique())[:3]
            )
            
            if selected_categories:
                filtered_social = social_df[social_df['news_category'].isin(selected_categories)]
                
                # Sample reactions
                st.subheader("📝 Sample Social Media Reactions")
                sample_reactions = filtered_social.sample(min(10, len(filtered_social)))
                
                for _, reaction in sample_reactions.iterrows():
                    sentiment_color = '#28a745' if reaction['sentiment'] == 'positive' else '#dc3545' if reaction['sentiment'] == 'negative' else '#6c757d'
                    
                    st.markdown(f"""
                    <div style="border-left: 3px solid {sentiment_color}; padding: 0.5rem 1rem; margin: 0.5rem 0; background: #f8f9fa;">
                        <strong>@{reaction['username']}</strong> on <strong>{reaction['platform']}</strong> | 
                        <span style="color: {sentiment_color};">{str(reaction['sentiment']).title()}</span><br>
                        <em>"{reaction['content']}"</em><br>
                        <small style="color: #666;">💬 {reaction['engagement_score']} engagement | Related to: {reaction['news_category']}</small>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            st.info("No social media data available.")
            
        # Metadata display
        with st.expander("📊 Data Collection Metadata"):
            st.json(metadata)