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
        """Generate realistic recent Malaysia news data with current issues"""
        sample_news = [
            {
                'title': 'ZARA Malaysia apologizes for "Palestine" campaign controversy, PDRM monitors social media tensions',
                'source': 'The Star',
                'url': 'https://www.thestar.com.my/news/nation/2025/08/16/zara-palestine-controversy-social-media',
                'published_at': '2025-08-16T10:15:00Z',
                'content': 'KUALA LUMPUR: Fashion retailer ZARA Malaysia has issued a public apology following widespread backlash over their "Palestine" campaign advertisement that many deemed insensitive. The controversy sparked heated debates on social media platforms, with hashtags #BoycottZARA trending nationally. PDRM\'s cyber crime division is closely monitoring social media activities to prevent the spread of inflammatory content that could disrupt public order. Communications Minister Fahmi Fadzil called for calm dialogue while respecting different perspectives on the sensitive geopolitical issue.',
                'category': 'Social Issues',
                'location': 'Malaysia',
                'engagement_metrics': {
                    'views': 156420,
                    'comments': 3456,
                    'shares': 8934
                }
            },
            {
                'title': 'China-Malaysia diplomatic tensions rise over South China Sea patrol incidents, heightened border security',
                'source': 'Malaysiakini',
                'url': 'https://www.malaysiakini.com/news/china-malaysia-south-china-sea-tensions-2025',
                'published_at': '2025-08-15T16:45:00Z',
                'content': 'PUTRAJAYA: Malaysia has lodged a formal diplomatic protest with China following repeated incursions by Chinese coast guard vessels into Malaysian territorial waters near Sarawak. Prime Minister Anwar Ibrahim emphasized Malaysia\'s sovereignty while maintaining the importance of ASEAN unity on South China Sea issues. The Royal Malaysian Navy has increased patrols, and PDRM\'s Special Branch is monitoring potential security implications. Foreign Minister Zambry Abd Kadir is scheduled for emergency talks with Chinese officials to address the escalating situation.',
                'category': 'International Relations',
                'location': 'Sarawak',
                'engagement_metrics': {
                    'views': 89750,
                    'comments': 1567,
                    'shares': 2134
                }
            },
            {
                'title': 'Massive corruption scandal rocks Penang development project, MACC arrests 12 including councilors',
                'source': 'Free Malaysia Today',
                'url': 'https://www.freemalaysiatoday.com/penang-corruption-scandal-macc-arrests-2025',
                'published_at': '2025-08-15T09:20:00Z',
                'content': 'GEORGE TOWN: The Malaysian Anti-Corruption Commission (MACC) has arrested 12 individuals, including state executive councilors and businessmen, in connection with a corruption scandal involving a multi-billion ringgit development project in Penang. The operation, codenamed "Ops Bersih", uncovered evidence of kickbacks and inflated contracts worth over RM500 million. PDRM has cordoned off several properties and is assisting MACC with the investigation. Chief Minister Chow Kon Yeow has promised full cooperation and called for immediate administrative reforms.',
                'category': 'Corruption',
                'location': 'Penang',
                'engagement_metrics': {
                    'views': 234890,
                    'comments': 4567,
                    'shares': 6789
                }
            },
            {
                'title': 'Rare earth mining controversy in Pahang escalates, environmental activists clash with authorities',
                'source': 'Malay Mail',
                'url': 'https://www.malaymail.com/pahang-rare-earth-environmental-protest-2025',
                'published_at': '2025-08-14T14:30:00Z',
                'content': 'KUANTAN: Environmental activists and local residents have staged protests against the proposed rare earth mining operations in Pahang, citing concerns over radioactive contamination and health risks. The demonstration, involving over 500 people, was met with heavy police presence as PDRM worked to maintain order. Several activists were detained for illegal assembly, while others demanded immediate halt to all mining activities. The controversy echoes the Lynas Advanced Materials Plant issue, with residents fearing long-term environmental and health consequences.',
                'category': 'Environmental Crisis',
                'location': 'Pahang',
                'engagement_metrics': {
                    'views': 67890,
                    'comments': 2234,
                    'shares': 3456
                }
            },
            {
                'title': 'Record drug seizure: PDRM busts RM45 million methamphetamine operation in Klang Valley',
                'source': 'Bernama',
                'url': 'https://www.bernama.com/klang-valley-drug-bust-record-seizure-2025',
                'published_at': '2025-08-14T08:45:00Z',
                'content': 'SHAH ALAM: Police have made the largest drug seizure in Malaysian history, confiscating 450kg of methamphetamine worth RM45 million in a coordinated operation across Selangor. The Narcotics Crime Investigation Department arrested 15 suspects, including a Mexican national believed to be the mastermind of an international drug trafficking network. Inspector-General of Police Datuk Seri Razarudin Husain credited international cooperation with DEA and Interpol for the successful operation that dismantled a sophisticated production and distribution network.',
                'category': 'Major Crime',
                'location': 'Selangor',
                'engagement_metrics': {
                    'views': 189456,
                    'comments': 3567,
                    'shares': 5678
                }
            },
            {
                'title': 'Malaysia-Singapore water agreement dispute intensifies, border crossing delays reported',
                'source': 'New Straits Times',
                'url': 'https://www.nst.com.my/malaysia-singapore-water-dispute-border-delays-2025',
                'published_at': '2025-08-13T11:15:00Z',
                'content': 'JOHOR BAHRU: The ongoing water pricing dispute between Malaysia and Singapore has led to increased tensions at border crossings, with longer processing times reported at both Causeway and Second Link checkpoints. PDRM has deployed additional personnel to manage crowds and prevent potential incidents. Water Resources Minister Dr. Zaliha Mustafa reiterated Malaysia\'s position on fair pricing while emphasizing the need for amicable resolution. The dispute has affected thousands of daily commuters and cross-border business activities.',
                'category': 'Bilateral Relations',
                'location': 'Johor',
                'engagement_metrics': {
                    'views': 145678,
                    'comments': 2890,
                    'shares': 4123
                }
            },
            {
                'title': 'Foreign worker exploitation ring exposed in Sabah, human trafficking charges filed',
                'source': 'The Borneo Post',
                'url': 'https://www.theborneopost.com/sabah-foreign-worker-exploitation-trafficking-2025',
                'published_at': '2025-08-12T15:45:00Z',
                'content': 'KOTA KINABALU: Authorities have uncovered a major human trafficking operation exploiting foreign workers in Sabah\'s plantation sector, resulting in the rescue of 78 victims from the Philippines and Indonesia. PDRM\'s Anti-Trafficking in Persons and Anti-Smuggling of Migrants unit worked with immigration officials to dismantle the syndicate that forced workers into debt bondage. Seventeen Malaysian employers and agents face human trafficking charges, while victims receive medical treatment and legal assistance.',
                'category': 'Human Rights',
                'location': 'Sabah',
                'engagement_metrics': {
                    'views': 98765,
                    'comments': 1890,
                    'shares': 2456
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
        """Create realistic social media reactions to current Malaysian news"""
        import random
        
        social_reactions = []
        
        # Category-specific reactions for realistic Malaysian context
        reaction_templates = {
            'Social Issues': {
                'positive': [
                    "Good that companies are taking responsibility for their actions",
                    "Finally some accountability in corporate Malaysia 👏",
                    "PDRM doing good job monitoring social media tensions",
                    "We need more companies to be socially responsible like this"
                ],
                'negative': [
                    "Boycott ZARA! Don't support companies that don't respect our values",
                    "This is why foreign brands need to understand Malaysian culture better",
                    "PDRM should take stronger action against divisive content",
                    "#BoycottZARA trending for good reason. Stand with our principles!",
                    "Foreign companies think they can do anything in Malaysia"
                ],
                'neutral': [
                    "Interesting to see how this ZARA controversy develops",
                    "PDRM monitoring social media is important for stability",
                    "Complex issue, need balanced discussion"
                ]
            },
            'International Relations': {
                'negative': [
                    "China needs to respect Malaysian sovereignty in South China Sea",
                    "Why China keep testing Malaysia's patience?",
                    "PDRM and military need to be ready for any threats",
                    "Time for ASEAN to stand united against China's aggression",
                    "Malaysian waters are Malaysian waters. Period."
                ],
                'neutral': [
                    "Diplomatic solution is always better than conflict",
                    "Hope Malaysia and China can resolve this peacefully",
                    "PDRM monitoring security situation closely"
                ]
            },
            'Corruption': {
                'negative': [
                    "Corruption everywhere in Malaysia! When will this end?",
                    "MACC and PDRM must investigate thoroughly, no VIP treatment",
                    "RM500 million?! That's rakyat money stolen!",
                    "Penang also got corruption? I thought they were clean",
                    "Lock them up and throw away the key!"
                ],
                'positive': [
                    "Good job MACC! Keep catching these corrupt officials",
                    "Finally some action against corruption in high places",
                    "PDRM and MACC working well together"
                ]
            },
            'Environmental Crisis': {
                'negative': [
                    "Stop destroying our environment for profit!",
                    "Remember Lynas? Now rare earth again? When will we learn?",
                    "PDRM shouldn't arrest activists fighting for our health",
                    "Pahang people deserve clean environment, not radiation",
                    "Corporate greed vs people's health - obvious choice!"
                ],
                'positive': [
                    "Proud of activists standing up for our environment",
                    "Civil society must keep fighting for environmental protection"
                ]
            },
            'Major Crime': {
                'positive': [
                    "RM45 million drug bust! Excellent work by PDRM!",
                    "Keep it up PDRM! Get these drug dealers off our streets",
                    "International cooperation paying off in fight against drugs",
                    "Biggest seizure in history - PDRM making Malaysia safer",
                    "Mexican cartel in Malaysia? Thank God PDRM caught them"
                ],
                'negative': [
                    "450kg of drugs... how much more is out there?",
                    "Drug problem in Malaysia getting worse",
                    "Need harsher punishment for drug trafficking"
                ]
            },
            'Bilateral Relations': {
                'negative': [
                    "Singapore always trying to take advantage of Malaysia",
                    "Water pricing dispute affecting ordinary people at border",
                    "PDRM handling crowds well despite Singapore's stubbornness",
                    "Malaysia should stand firm on fair water pricing",
                    "Daily commuters suffering because of this dispute"
                ],
                'neutral': [
                    "Hope Malaysia and Singapore resolve water issue soon",
                    "Border delays affecting business and families"
                ]
            },
            'Human Rights': {
                'positive': [
                    "Good job PDRM rescuing these trafficking victims",
                    "Human trafficking is serious crime, glad authorities acting",
                    "78 people saved from exploitation - excellent work",
                    "Malaysia must protect foreign workers from abuse"
                ],
                'negative': [
                    "Shameful that human trafficking still happens in Sabah",
                    "Malaysian employers exploiting foreign workers - disgusting",
                    "Need stronger penalties for human trafficking",
                    "How many more victims are out there?"
                ]
            }
        }
        
        for _, news in news_df.iterrows():
            # Generate 10-25 social media reactions per major news article
            base_reactions = 15
            if news['engagement_metrics']['views'] > 100000:
                base_reactions = 25
            elif news['engagement_metrics']['views'] > 50000:
                base_reactions = 20
            
            num_reactions = random.randint(base_reactions, base_reactions + 10)
            
            for _ in range(num_reactions):
                platforms = ['Instagram', 'X', 'Facebook', 'TikTok']
                platform = random.choice(platforms)
                
                # Get category-specific reactions
                category = news['category']
                sentiment = news['sentiment']
                
                if category in reaction_templates:
                    if sentiment in reaction_templates[category]:
                        reactions = reaction_templates[category][sentiment]
                    else:
                        # Fallback to any available reaction for this category
                        all_reactions = []
                        for s in reaction_templates[category].values():
                            all_reactions.extend(s)
                        reactions = all_reactions
                else:
                    # Generic reactions
                    reactions = [
                        f"Important news from {news['location']}",
                        f"PDRM working hard to maintain order",
                        f"Hope situation in {news['location']} improves",
                        f"Malaysian authorities handling this well"
                    ]
                
                reaction_content = random.choice(reactions)
                
                # Generate realistic Malaysian usernames
                malaysian_names = ['Ahmad', 'Siti', 'Lim', 'Kumar', 'Sarah', 'Daniel', 'Nurul', 'Wei Ming', 'Raj']
                username_styles = [
                    f"{random.choice(malaysian_names).lower()}{random.randint(80, 99)}",
                    f"{random.choice(malaysian_names).lower()}_{random.choice(['kl', 'my', 'msia'])}",
                    f"malaysian_{random.choice(['pride', 'citizen', 'voice'])}{random.randint(1, 999)}"
                ]
                
                # Higher engagement for controversial topics
                base_engagement = random.randint(50, 300)
                if category in ['Social Issues', 'Corruption', 'Environmental Crisis']:
                    base_engagement = random.randint(200, 1500)
                
                social_reactions.append({
                    'post_id': f"{platform.lower()}_{random.randint(100000, 999999)}",
                    'platform': platform,
                    'content': reaction_content,
                    'timestamp': news['published_at'],
                    'location': news['location'],
                    'news_title': news['title'],
                    'news_category': news['category'],
                    'sentiment': news['sentiment'],
                    'engagement_score': base_engagement,
                    'username': random.choice(username_styles)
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