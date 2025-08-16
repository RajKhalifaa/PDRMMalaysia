import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
from ml_models import SentimentAnalyzer, TextPreprocessor
import trafilatura

class MalaysiaNewsAnalytics:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.color_scheme = {
            'primary': '#1f4e79',
            'secondary': '#2d5aa0',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'info': '#17a2b8'
        }
        
        # Malaysian news sources
        self.news_sources = {
            'The Star': 'https://www.thestar.com.my',
            'New Straits Times': 'https://www.nst.com.my',  
            'Malaysiakini': 'https://www.malaysiakini.com',
            'Bernama': 'https://www.bernama.com',
            'Free Malaysia Today': 'https://www.freemalaysiatoday.com',
            'Malay Mail': 'https://www.malaymail.com'
        }
        
    def generate_sample_news_data(self):
        """Generate sample Malaysia news data for demo purposes"""
        sample_news = [
            {
                'title': 'PDRM launches new community policing initiative in Klang Valley',
                'source': 'The Star',
                'url': 'https://www.thestar.com.my/news/nation/2025/08/15/pdrm-community-policing-klang-valley',
                'published_at': '2025-08-15T14:30:00Z',
                'content': 'The Royal Malaysia Police (PDRM) has announced the launch of a comprehensive community policing initiative across the Klang Valley. The program aims to strengthen relationships between police and local communities through increased patrol visibility, community engagement sessions, and the establishment of new police beat bases in residential areas. Inspector-General of Police Datuk Seri Razarudin Husain emphasized that this initiative is part of PDRM\'s commitment to ensuring public safety and building trust within communities.',
                'category': 'Law Enforcement',
                'location': 'Klang Valley',
                'engagement_metrics': {
                    'views': 15420,
                    'comments': 89,
                    'shares': 156
                }
            },
            {
                'title': 'Drug trafficking syndicate busted in Johor, RM2.3 million worth of drugs seized',
                'source': 'Bernama',
                'url': 'https://www.bernama.com/en/general/news.php?id=2234567',
                'published_at': '2025-08-15T09:15:00Z',
                'content': 'JOHOR BAHRU: Police have successfully dismantled a major drug trafficking syndicate operating between Malaysia and Singapore, seizing drugs worth RM2.3 million in a series of coordinated raids. Twelve suspects, including the mastermind, were arrested in operations conducted across Johor Bahru, Kulai, and Pontian. Johor police chief Datuk Kamarul Zaman Mamat said the syndicate had been operating for over two years, using sophisticated methods to smuggle methamphetamine and heroin across the border.',
                'category': 'Crime',
                'location': 'Johor',
                'engagement_metrics': {
                    'views': 28750,
                    'comments': 234,
                    'shares': 445
                }
            },
            {
                'title': 'Road safety campaign launched ahead of Merdeka celebrations',
                'source': 'New Straits Times',
                'url': 'https://www.nst.com.my/news/nation/2025/08/1234567/road-safety-campaign-merdeka',
                'published_at': '2025-08-14T16:45:00Z',
                'content': 'The Road Transport Department (JPJ) and PDRM have jointly launched an intensive road safety campaign in preparation for the upcoming Merdeka Day celebrations. The campaign includes enhanced enforcement operations, public awareness programs, and increased patrol activities along major highways. Transport Minister Anthony Loke announced that special attention will be given to preventing drunk driving, speeding, and other traffic violations during the festive period.',
                'category': 'Public Safety',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 12340,
                    'comments': 67,
                    'shares': 123
                }
            },
            {
                'title': 'Cybercrime unit recovers RM1.8 million in online scam investigation',
                'source': 'Malay Mail',
                'url': 'https://www.malaymail.com/news/malaysia/2025/08/14/cybercrime-scam-recovery/123456',
                'published_at': '2025-08-14T11:20:00Z',
                'content': 'KUALA LUMPUR: The Commercial Crime Investigation Department\'s cybercrime unit has successfully recovered RM1.8 million in assets linked to an elaborate online investment scam. The operation, conducted in partnership with Bank Negara Malaysia, resulted in the freezing of multiple bank accounts and the arrest of seven suspects. Deputy Inspector-General of Police Datuk Seri Ayob Khan Mydin Pitchay urged the public to remain vigilant against online scams and verify investment opportunities through official channels.',
                'category': 'Cybercrime',
                'location': 'Kuala Lumpur',
                'engagement_metrics': {
                    'views': 19850,
                    'comments': 142,
                    'shares': 298
                }
            },
            {
                'title': 'New police station opens in Cyberjaya to serve growing population',
                'source': 'The Star',
                'url': 'https://www.thestar.com.my/metro/metro-news/2025/08/13/new-police-station-cyberjaya',
                'published_at': '2025-08-13T13:10:00Z',
                'content': 'CYBERJAYA: A new state-of-the-art police station was officially opened in Cyberjaya to better serve the area\'s growing population and business community. The facility features modern crime investigation units, a cyber security division, and community policing services. Selangor Police Chief Datuk Hussein Omar Khan said the new station will significantly improve response times and provide specialized services for the tech hub\'s unique security needs.',
                'category': 'Infrastructure',
                'location': 'Cyberjaya',
                'engagement_metrics': {
                    'views': 8750,
                    'comments': 45,
                    'shares': 78
                }
            },
            {
                'title': 'PDRM warns public about fake police officer scams in Penang',
                'source': 'Free Malaysia Today',
                'url': 'https://www.freemalaysiatoday.com/category/nation/2025/08/12/fake-police-scam-penang',
                'published_at': '2025-08-12T15:30:00Z',
                'content': 'GEORGE TOWN: Penang police have issued a warning about a surge in scam cases involving criminals impersonating police officers to extort money from victims. At least 15 cases have been reported in the past month, with total losses exceeding RM500,000. State Commercial Crime Investigation Department chief ACP Ramli Md Yunus advised the public to verify any police-related calls through official channels and never transfer money based on phone instructions.',
                'category': 'Public Alert',
                'location': 'Penang', 
                'engagement_metrics': {
                    'views': 22100,
                    'comments': 178,
                    'shares': 356
                }
            }
        ]
        
        return pd.DataFrame(sample_news)
    
    def analyze_news_sentiment(self, news_df):
        """Analyze sentiment of news articles"""
        if news_df.empty:
            return news_df
        
        # Initialize sentiment analyzer
        sentiment_analyzer = SentimentAnalyzer()
        
        # Use simple keyword-based sentiment for demo (to avoid retraining)
        sentiments = []
        for content in news_df['content']:
            content_lower = content.lower()
            
            positive_keywords = ['success', 'launch', 'recover', 'excellent', 'improve', 'good', 'open', 'strengthen']
            negative_keywords = ['scam', 'crime', 'arrest', 'seized', 'bust', 'warning', 'fraud', 'illegal']
            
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
    
    def create_social_media_simulation(self, news_df):
        """Create simulated social media reactions to news"""
        import random
        
        social_reactions = []
        
        for _, news in news_df.iterrows():
            # Generate 5-15 social media reactions per news article
            num_reactions = random.randint(5, 15)
            
            for _ in range(num_reactions):
                platforms = ['Instagram', 'X', 'Facebook', 'TikTok']
                platform = random.choice(platforms)
                
                # Generate reaction based on news sentiment and category
                if news['sentiment'] == 'positive':
                    reactions = [
                        f"Good job PDRM! {news['location']} getting safer 👮‍♂️",
                        f"Finally some positive news from {news['location']} 👏",
                        f"Appreciate the hard work by our police force 🙏",
                        f"This is why I trust PDRM to keep us safe ❤️"
                    ]
                elif news['sentiment'] == 'negative':
                    reactions = [
                        f"Scary what's happening in {news['location']} nowadays 😰",
                        f"Hope PDRM can prevent more cases like this",
                        f"Need more police patrol in {news['location']} area",
                        f"When will this stop? {news['location']} not safe anymore"
                    ]
                else:
                    reactions = [
                        f"Saw this news about {news['location']} 📰",
                        f"PDRM working hard in {news['location']}",
                        f"Hope situation improves in {news['location']}",
                        f"Thanks for the update on {news['location']}"
                    ]
                
                reaction_content = random.choice(reactions)
                
                social_reactions.append({
                    'post_id': f"{platform.lower()}_{random.randint(100000, 999999)}",
                    'platform': platform,
                    'content': reaction_content,
                    'timestamp': news['published_at'],
                    'location': news['location'],
                    'news_title': news['title'],
                    'news_category': news['category'],
                    'sentiment': news['sentiment'],
                    'engagement_score': random.randint(50, 500),
                    'username': f"user{random.randint(1000, 9999)}"
                })
        
        return pd.DataFrame(social_reactions)
    
    def render_news_dashboard(self):
        """Render the news analytics dashboard"""
        st.header("📰 Malaysia Latest News & Social Media Analytics")
        st.markdown("Real-time analysis of Malaysian news and corresponding social media reactions")
        
        # Load and analyze news data
        news_df = self.generate_sample_news_data()
        news_df = self.analyze_news_sentiment(news_df)
        
        # Generate social media simulation
        social_df = self.create_social_media_simulation(news_df)
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Latest News Articles", len(news_df))
        with col2:
            st.metric("Social Media Reactions", len(social_df))
        with col3:
            avg_engagement = news_df['engagement_metrics'].apply(lambda x: x['views']).mean()
            st.metric("Avg. News Views", f"{avg_engagement:,.0f}")
        with col4:
            total_social_engagement = social_df['engagement_score'].sum()
            st.metric("Social Media Engagement", f"{total_social_engagement:,}")
        
        # News sentiment overview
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
                    marker_color=[colors.get(platform, '#6c757d') for platform in platform_counts.index]
                )
            ])
            fig.update_layout(height=300, margin=dict(t=50, b=10, l=10, r=10))
            st.plotly_chart(fig, use_container_width=True)
        
        # Latest news articles
        st.subheader("🗞️ Latest News Articles")
        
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
                        <span style="background: {sentiment_color}; color: white; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;">{news['sentiment'].title()}</span>
                    </div>
                    <p style="margin-bottom: 0.5rem; color: #666;">{news['content'][:200]}...</p>
                    <div style="font-size: 0.8rem; color: #888;">
                        Views: {news['engagement_metrics']['views']:,} | Comments: {news['engagement_metrics']['comments']} | Shares: {news['engagement_metrics']['shares']} | Published: {news['published_at'][:16]}
                    </div>
                </div>
                """, unsafe_allow_html=True)
        
        # Social media reactions analysis
        st.subheader("💬 Social Media Reactions to News")
        
        # Filter by news category
        selected_categories = st.multiselect(
            "Filter by news category:",
            options=social_df['news_category'].unique(),
            default=social_df['news_category'].unique()
        )
        
        filtered_social = social_df[social_df['news_category'].isin(selected_categories)]
        
        # Social media reactions table
        if not filtered_social.empty:
            st.markdown(f"**{len(filtered_social)} social media reactions to selected news categories**")
            
            display_social = filtered_social[['platform', 'content', 'news_title', 'sentiment', 'engagement_score', 'location']].copy()
            display_social.columns = ['Platform', 'Social Media Post', 'Related News', 'Sentiment', 'Engagement', 'Location']
            
            st.dataframe(display_social, height=400, use_container_width=True)
            
            # Engagement by location
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("🗺️ Engagement by Location")
                location_engagement = filtered_social.groupby('location')['engagement_score'].sum().sort_values(ascending=False)
                
                fig = go.Figure(data=[
                    go.Bar(x=location_engagement.values, y=location_engagement.index, orientation='h')
                ])
                fig.update_layout(height=300, margin=dict(t=30, b=10, l=10, r=10))
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.subheader("📊 Sentiment by News Category")
                category_sentiment = filtered_social.groupby(['news_category', 'sentiment']).size().unstack(fill_value=0)
                
                fig = go.Figure()
                colors = {'positive': '#28a745', 'neutral': '#6c757d', 'negative': '#dc3545'}
                
                for sentiment in colors.keys():
                    if sentiment in category_sentiment.columns:
                        fig.add_trace(go.Bar(
                            name=sentiment.title(),
                            x=category_sentiment.index,
                            y=category_sentiment[sentiment],
                            marker_color=colors[sentiment]
                        ))
                
                fig.update_layout(barmode='stack', height=300, margin=dict(t=30, b=10, l=10, r=10))
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No social media reactions found for the selected categories.")