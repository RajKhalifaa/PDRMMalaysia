import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker
import re

class SocialMediaDataGenerator:
    def __init__(self):
        self.fake = Faker('ms_MY')  # Malaysian locale
        
        # PDRM-related keywords and contexts
        self.pdrm_keywords = [
            'PDRM', 'Polis DiRaja Malaysia', 'Royal Malaysia Police', 'polis',
            'Datuk Seri Razarudin', 'Bukit Aman', 'mata-mata', 'patrol',
            'roadblock', 'saman', 'ops', 'operasi', 'bantuan polis',
            'laporan polis', 'balai polis', 'IPD', 'IPK'
        ]
        
        # Malaysian locations
        self.locations = [
            'Kuala Lumpur', 'Selangor', 'Johor', 'Penang', 'Perak', 'Kedah',
            'Kelantan', 'Terengganu', 'Pahang', 'Negeri Sembilan', 'Melaka',
            'Perlis', 'Sabah', 'Sarawak', 'Putrajaya', 'Labuan'
        ]
        
        # Content templates for different categories
        self.content_templates = {
            'complaint': [
                "Kenapa {location} punya polis lambat sangat respond? Dah 2 jam tunggu",
                "PDRM {location} service teruk, saman je pandai",
                "Polis patrol mana? Pencuri masuk rumah takde siapa",
                "Roadblock {location} jam teruk, kenapa tak buat proper planning?",
                "Balai polis {location} attitude pekerja kurang baik"
            ],
            'compliment': [
                "Terima kasih PDRM {location} tolong case saya, very professional",
                "Polis patrol {location} sangat helpful, keep up good work!",
                "PDRM response time excellent, dalam 15 minit dah sampai",
                "Good job PDRM {location}, pencuri caught within 24 hours",
                "Appreciate polis {location} yang tolong accident hari tu"
            ],
            'general': [
                "Nampak PDRM patrol {location} hari ni, good to see presence",
                "Ops PDRM {location} ongoing, traffic slow",
                "PDRM {location} roadblock check, remember bring IC",
                "Police station {location} quite busy today",
                "PDRM announcement about new safety measures in {location}"
            ],
            'incident': [
                "Breaking: Major accident {location}, PDRM on scene",
                "PDRM {location} arrest syndicate in drug bust operation",
                "Emergency: PDRM responds to armed robbery in {location}",
                "PDRM {location} investigating hit and run case",
                "Security alert: PDRM increases patrol in {location}"
            ]
        }
        
        # Platform-specific characteristics
        self.platform_characteristics = {
            'Instagram': {
                'hashtags': ['#PDRM', '#PolisKita', '#Malaysia', '#Safety', '#Security'],
                'engagement_range': (50, 2000),
                'length_range': (50, 200)
            },
            'X': {
                'hashtags': ['#PDRM', '#MalaysiaPolice', '#BreakingNews', '#Safety'],
                'engagement_range': (20, 1500),
                'length_range': (30, 280)
            },
            'TikTok': {
                'hashtags': ['#PDRM', '#PolisKita', '#FYP', '#Malaysia', '#Viral'],
                'engagement_range': (100, 5000),
                'length_range': (20, 150)
            },
            'Facebook': {
                'hashtags': ['#PDRM', '#CommunityPolicing', '#Malaysia', '#PublicSafety'],
                'engagement_range': (30, 1000),
                'length_range': (100, 500)
            }
        }

    def generate_content(self, category, platform):
        """Generate realistic social media content"""
        location = random.choice(self.locations)
        template = random.choice(self.content_templates[category])
        content = template.format(location=location)
        
        # Add platform-specific elements
        if random.random() < 0.7:  # 70% chance of hashtags
            hashtags = random.sample(
                self.platform_characteristics[platform]['hashtags'], 
                random.randint(1, 3)
            )
            content += " " + " ".join(hashtags)
            
        # Add emojis based on category
        emoji_map = {
            'complaint': ['😠', '😤', '🤬', '😡'],
            'compliment': ['👍', '😊', '🙏', '❤️', '💪'],
            'general': ['📢', 'ℹ️', '👮‍♂️', '🚔'],
            'incident': ['🚨', '⚠️', '🔴', '📰']
        }
        
        if random.random() < 0.5:  # 50% chance of emoji
            emoji = random.choice(emoji_map[category])
            content = emoji + " " + content
            
        return content, location

    def generate_engagement_metrics(self, platform, sentiment, category):
        """Generate realistic engagement metrics"""
        base_range = self.platform_characteristics[platform]['engagement_range']
        
        # Adjust engagement based on sentiment and category
        multiplier = 1.0
        if sentiment == 'negative':
            multiplier = 1.5  # Negative content gets more engagement
        elif sentiment == 'positive':
            multiplier = 1.2
            
        if category == 'incident':
            multiplier *= 2.0  # Incidents get much more engagement
            
        min_engagement = int(base_range[0] * multiplier)
        max_engagement = int(base_range[1] * multiplier)
        
        total_engagement = random.randint(min_engagement, max_engagement)
        
        # Distribute engagement across metrics
        likes = int(total_engagement * random.uniform(0.6, 0.8))
        shares = int(total_engagement * random.uniform(0.1, 0.2))
        comments = total_engagement - likes - shares
        
        return {
            'likes': max(0, likes),
            'shares': max(0, shares),
            'comments': max(0, comments),
            'engagement_score': total_engagement
        }

    def generate_user_profile(self, platform):
        """Generate realistic user profile"""
        user_types = ['public', 'news_outlet', 'government', 'business', 'activist']
        user_type = random.choice(user_types)
        
        if user_type == 'news_outlet':
            username = f"{random.choice(['Berita', 'News', 'Sinar', 'Metro', 'Harian'])}{random.randint(1, 999)}"
            followers = random.randint(10000, 500000)
        elif user_type == 'government':
            username = f"Official{random.choice(['KL', 'MY', 'Gov'])}{random.randint(1, 100)}"
            followers = random.randint(5000, 100000)
        else:
            username = self.fake.user_name()
            followers = random.randint(50, 10000)
            
        return {
            'username': username,
            'followers': followers,
            'user_type': user_type,
            'verified': user_type in ['news_outlet', 'government'] and random.random() < 0.8
        }

    def generate_comprehensive_dataset(self, num_posts=1000):
        """Generate comprehensive social media dataset"""
        data = []
        
        # Time range: last 30 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        platforms = list(self.platform_characteristics.keys())
        categories = list(self.content_templates.keys())
        
        for _ in range(num_posts):
            # Random selections
            platform = random.choice(platforms)
            category = random.choice(categories)
            
            # Generate timestamp (more recent posts more likely)
            days_ago = int(np.random.exponential(5))  # Exponential distribution
            days_ago = min(days_ago, 30)
            timestamp = end_date - timedelta(
                days=days_ago,
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59)
            )
            
            # Generate content and location
            content, location = self.generate_content(category, platform)
            
            # Generate user profile
            user_profile = self.generate_user_profile(platform)
            
            # Pre-assign sentiment for realistic distribution
            sentiment_weights = {
                'complaint': {'negative': 0.8, 'neutral': 0.15, 'positive': 0.05},
                'compliment': {'positive': 0.85, 'neutral': 0.1, 'negative': 0.05},
                'general': {'neutral': 0.6, 'positive': 0.25, 'negative': 0.15},
                'incident': {'negative': 0.5, 'neutral': 0.4, 'positive': 0.1}
            }
            
            sentiment = np.random.choice(
                ['positive', 'negative', 'neutral'],
                p=list(sentiment_weights[category].values())
            )
            
            # Generate engagement metrics
            engagement = self.generate_engagement_metrics(platform, sentiment, category)
            
            # Compile post data
            post_data = {
                'post_id': f"{platform.lower()}_{random.randint(100000, 999999)}",
                'platform': platform,
                'content': content,
                'timestamp': timestamp.isoformat(),
                'location': location,
                'category': category,
                'username': user_profile['username'],
                'followers': user_profile['followers'],
                'user_type': user_profile['user_type'],
                'verified': user_profile['verified'],
                'likes': engagement['likes'],
                'shares': engagement['shares'],
                'comments': engagement['comments'],
                'engagement_score': engagement['engagement_score'],
                'language': 'mixed' if random.random() < 0.7 else 'english',  # Malaysian context
                'has_media': random.random() < 0.4,  # 40% have media
                'is_repost': random.random() < 0.2   # 20% are reposts
            }
            
            data.append(post_data)
        
        # Convert to DataFrame and sort by timestamp
        df = pd.DataFrame(data)
        df = df.sort_values('timestamp').reset_index(drop=True)
        
        return df

    def add_trending_topics(self, df, num_trending=5):
        """Add trending topics analysis to the dataset"""
        # Extract keywords from content
        all_content = ' '.join(df['content'].astype(str))
        
        # Simple keyword extraction (in real implementation, use more sophisticated NLP)
        keywords = []
        for keyword in self.pdrm_keywords:
            count = all_content.lower().count(keyword.lower())
            if count > 0:
                keywords.append({'keyword': keyword, 'count': count})
        
        # Sort and get top trending
        trending = sorted(keywords, key=lambda x: x['count'], reverse=True)[:num_trending]
        
        return trending
