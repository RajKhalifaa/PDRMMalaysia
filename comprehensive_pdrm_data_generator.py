#!/usr/bin/env python3
"""
Comprehensive PDRM Social Media Analytics Data Generator
Generates realistic social media data focused on PDRM mentions with complete Malaysian coverage
"""

import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict
import json
from faker import Faker

class ComprehensivePDRMDataGenerator:
    def __init__(self):
        self.fake = Faker('en_US')
        self.platforms = ['X', 'Facebook', 'Instagram', 'TikTok']
        
        # Complete Malaysian states and major cities
        self.malaysian_locations = {
            'Johor': ['Johor Bahru', 'Batu Pahat', 'Muar', 'Kluang', 'Pontian', 'Segamat', 'Mersing'],
            'Kedah': ['Alor Setar', 'Sungai Petani', 'Kulim', 'Langkawi', 'Pendang', 'Baling'],
            'Kelantan': ['Kota Bharu', 'Tanah Merah', 'Machang', 'Pasir Mas', 'Tumpat', 'Gua Musang'],
            'Melaka': ['Melaka City', 'Ayer Keroh', 'Jasin', 'Merlimau', 'Masjid Tanah'],
            'Negeri Sembilan': ['Seremban', 'Port Dickson', 'Nilai', 'Bahau', 'Tampin', 'Rembau'],
            'Pahang': ['Kuantan', 'Temerloh', 'Bentong', 'Raub', 'Pekan', 'Jerantut', 'Cameron Highlands'],
            'Penang': ['George Town', 'Butterworth', 'Bukit Mertajam', 'Nibong Tebal', 'Balik Pulau'],
            'Perak': ['Ipoh', 'Taiping', 'Sitiawan', 'Kampar', 'Teluk Intan', 'Parit Buntar', 'Kuala Kangsar'],
            'Perlis': ['Kangar', 'Arau', 'Padang Besar', 'Wang Kelian'],
            'Sabah': ['Kota Kinabalu', 'Sandakan', 'Tawau', 'Lahad Datu', 'Keningau', 'Beaufort', 'Papar'],
            'Sarawak': ['Kuching', 'Miri', 'Sibu', 'Bintulu', 'Limbang', 'Samarahan', 'Sri Aman'],
            'Selangor': ['Shah Alam', 'Petaling Jaya', 'Subang Jaya', 'Klang', 'Ampang', 'Kajang', 'Puchong'],
            'Terengganu': ['Kuala Terengganu', 'Dungun', 'Kemaman', 'Marang', 'Besut', 'Setiu'],
            'Kuala Lumpur': ['KLCC', 'Chow Kit', 'Bukit Bintang', 'Bangsar', 'Mont Kiara', 'Wangsa Maju'],
            'Putrajaya': ['Precinct 1', 'Precinct 8', 'Precinct 9', 'Precinct 14', 'Precinct 16'],
            'Labuan': ['Victoria', 'Rancha-Rancha', 'Pohon Batu']
        }
        
        # PDRM-focused content templates
        self.pdrm_content_templates = {
            'compliment': [
                "Terima kasih PDRM atas kerja keras melindungi rakyat Malaysia 🇲🇾👮‍♂️",
                "Good job PDRM! Quick response to emergency call in {location}",
                "PDRM patrol very professional today at {location}. Keep up the good work!",
                "Appreciate PDRM traffic police helping with jam at {location}",
                "Thank you PDRM for successful crime prevention operation in {location}",
                "PDRM officers very helpful during accident at {location}",
                "Salute to PDRM for maintaining peace and order in {location}",
                "Great work PDRM! Crime rate decreasing in {location} thanks to your efforts",
                "PDRM community policing program in {location} very effective",
                "Proud of our PDRM officers serving with dedication in {location}"
            ],
            'complaint': [
                "PDRM response time very slow in {location}. Please improve!",
                "Traffic police at {location} not managing congestion properly",
                "Reported crime in {location} but PDRM still no action taken",
                "Why PDRM roadblock causing massive jam in {location}?",
                "PDRM patrol car always not around when needed in {location}",
                "Waiting 2 hours for PDRM to respond to accident in {location}",
                "PDRM should increase patrols in {location}, crime getting worse",
                "Traffic summons system in {location} not fair, PDRM please explain",
                "PDRM station in {location} always crowded, need more staff",
                "Why PDRM officers at {location} attitude kurang baik?"
            ],
            'incident': [
                "BREAKING: PDRM conducting major operation in {location} right now",
                "PDRM arrests suspected drug dealers in {location} this morning",
                "Multiple PDRM units responding to incident at {location}",
                "PDRM roadblock at {location} checking for illegal items",
                "Emergency: PDRM and bomba rushing to {location}",
                "PDRM crime scene investigation ongoing at {location}",
                "High-speed chase: PDRM pursuing suspects through {location}",
                "PDRM special forces deployed for security operation in {location}",
                "Bank robbery suspect arrested by PDRM in {location}",
                "PDRM investigating hit-and-run case in {location}"
            ],
            'general': [
                "PDRM patrol car spotted in {location} area",
                "Saw PDRM officers doing community engagement at {location}",
                "PDRM traffic police managing flow at {location}",
                "Regular PDRM presence at {location} market area",
                "PDRM mobile police station setting up at {location}",
                "PDRM crime prevention talk happening at {location}",
                "School visit by PDRM officers in {location} today",
                "PDRM recruitment drive ongoing at {location}",
                "PDRM community policing meeting scheduled for {location}",
                "PDRM safety awareness campaign launch at {location}"
            ]
        }
        
        # User demographic profiles
        self.user_profiles = {
            'concerned_citizen': {
                'weight': 0.45,
                'username_patterns': ['citizen_{id}', 'rakyat_malaysia_{id}', 'concerned_parent_{id}'],
                'follower_range': (50, 2000),
                'sentiment_weights': {'positive': 0.30, 'negative': 0.40, 'neutral': 0.30}
            },
            'local_resident': {
                'weight': 0.30,
                'username_patterns': ['{state}_resident_{id}', 'local_{location}_{id}', '{state}_citizen_{id}'],
                'follower_range': (100, 5000),
                'sentiment_weights': {'positive': 0.35, 'negative': 0.35, 'neutral': 0.30}
            },
            'activist': {
                'weight': 0.15,
                'username_patterns': ['justice_seeker_{id}', 'malaysia_watch_{id}', 'transparency_{id}'],
                'follower_range': (500, 15000),
                'sentiment_weights': {'positive': 0.20, 'negative': 0.60, 'neutral': 0.20}
            },
            'supportive_community': {
                'weight': 0.10,
                'username_patterns': ['support_pdrm_{id}', 'blue_family_{id}', 'law_order_{id}'],
                'follower_range': (200, 8000),
                'sentiment_weights': {'positive': 0.70, 'negative': 0.10, 'neutral': 0.20}
            }
        }
    
    def get_random_location(self) -> Dict[str, str]:
        """Get random Malaysian location with state and city"""
        state = random.choice(list(self.malaysian_locations.keys()))
        city = random.choice(self.malaysian_locations[state])
        return {'state': state, 'city': city, 'location': f"{city}, {state}"}
    
    def generate_realistic_username(self, profile_type: str, location: Dict) -> str:
        """Generate realistic username based on user profile and location"""
        profile = self.user_profiles[profile_type]
        pattern = random.choice(profile['username_patterns'])
        
        # Format with location-specific data
        format_data = {
            'id': random.randint(1, 9999),
            'state': location['state'].lower().replace(' ', '_'),
            'location': location['city'].lower().replace(' ', '_')
        }
        
        try:
            return pattern.format(**format_data)
        except KeyError:
            # Fallback for patterns without location placeholders
            return pattern.format(id=format_data['id'])
    
    def calculate_engagement_metrics(self, platform: str, sentiment: str, category: str) -> Dict:
        """Calculate realistic engagement metrics based on platform, sentiment, and category"""
        
        base_engagement = {
            'X': random.randint(10, 800),
            'Facebook': random.randint(15, 1200),
            'Instagram': random.randint(25, 1500),
            'TikTok': random.randint(50, 2500)
        }
        
        engagement = base_engagement[platform]
        
        # Adjust for sentiment (negative content gets more engagement)
        sentiment_multiplier = {
            'negative': 1.4,
            'positive': 0.9,
            'neutral': 0.8
        }
        engagement = int(engagement * sentiment_multiplier[sentiment])
        
        # Adjust for category (incidents get highest engagement)
        category_multiplier = {
            'incident': 1.5,
            'complaint': 1.3,
            'compliment': 1.1,
            'general': 1.0
        }
        engagement = int(engagement * category_multiplier[category])
        
        # Calculate individual metrics based on platform behavior
        if platform == 'X':
            likes = int(engagement * 0.65)
            shares = int(engagement * 0.25)  # Retweets
            comments = int(engagement * 0.10)
        elif platform == 'Facebook':
            likes = int(engagement * 0.70)
            shares = int(engagement * 0.18)
            comments = int(engagement * 0.12)
        elif platform == 'Instagram':
            likes = int(engagement * 0.80)
            shares = int(engagement * 0.08)  # Story shares
            comments = int(engagement * 0.12)
        else:  # TikTok
            likes = int(engagement * 0.75)
            shares = int(engagement * 0.12)
            comments = int(engagement * 0.13)
        
        return {
            'engagement_score': engagement,
            'likes': likes,
            'shares': shares,
            'comments': comments,
            'reach': int(engagement * random.uniform(2.5, 8.0)),
            'impressions': int(engagement * random.uniform(5.0, 15.0))
        }
    
    def determine_sentiment_from_category(self, category: str, profile_type: str) -> str:
        """Determine sentiment based on content category and user profile"""
        profile = self.user_profiles[profile_type]
        weights = profile['sentiment_weights']
        
        # Adjust weights based on category
        if category == 'complaint':
            weights = {'positive': 0.05, 'negative': 0.85, 'neutral': 0.10}
        elif category == 'compliment':
            weights = {'positive': 0.90, 'negative': 0.05, 'neutral': 0.05}
        elif category == 'incident':
            weights = {'positive': 0.15, 'negative': 0.60, 'neutral': 0.25}
        
        return random.choices(
            list(weights.keys()),
            weights=list(weights.values()),
            k=1
        )[0]
    
    def generate_comprehensive_dataset(self, num_posts: int = 2500) -> pd.DataFrame:
        """Generate comprehensive PDRM social media dataset"""
        print(f"🔄 Generating comprehensive PDRM social media dataset ({num_posts:,} posts)...")
        
        social_posts = []
        
        # Generate posts over the last 30 days
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        for i in range(num_posts):
            # Select user profile type
            profile_type = random.choices(
                list(self.user_profiles.keys()),
                weights=[p['weight'] for p in self.user_profiles.values()],
                k=1
            )[0]
            
            # Select location
            location = self.get_random_location()
            
            # Select category and platform
            category = random.choice(['compliment', 'complaint', 'incident', 'general'])
            platform = random.choice(self.platforms)
            
            # Determine sentiment
            sentiment = self.determine_sentiment_from_category(category, profile_type)
            
            # Generate content
            content_template = random.choice(self.pdrm_content_templates[category])
            content = content_template.format(location=location['location'])
            
            # Add Malaysian context variations
            if random.random() < 0.2:  # 20% chance for Malaysian slang
                malaysian_additions = [" lah", " kan", " jer", " la"]
                content += random.choice(malaysian_additions)
            
            if random.random() < 0.15:  # 15% chance for emoji
                emoji_map = {
                    'compliment': ['👍', '🙏', '💪', '🇲🇾', '👮‍♂️'],
                    'complaint': ['😤', '😠', '🤔', '😑'],
                    'incident': ['🚨', '⚠️', '🚔'],
                    'general': ['👀', '📍', '🚗']
                }
                content += " " + random.choice(emoji_map[category])
            
            # Generate username
            username = self.generate_realistic_username(profile_type, location)
            
            # Generate engagement metrics
            engagement = self.calculate_engagement_metrics(platform, sentiment, category)
            
            # Generate follower count based on profile
            profile = self.user_profiles[profile_type]
            follower_count = random.randint(*profile['follower_range'])
            
            # Generate timestamp
            post_timestamp = start_date + timedelta(
                seconds=random.randint(0, int((end_date - start_date).total_seconds()))
            )
            
            # Create post data
            social_posts.append({
                'post_id': f"{platform.lower()}_{random.randint(100000, 999999)}",
                'platform': platform,
                'content': content,
                'timestamp': post_timestamp.isoformat(),
                'location': location['location'],
                'state': location['state'],
                'city': location['city'],
                'sentiment': sentiment,
                'category': category,
                'username': username,
                'user_type': profile_type,
                'verified': random.choices([True, False], weights=[0.03, 0.97], k=1)[0],
                'followers': follower_count,
                **engagement
            })
            
            # Progress indicator
            if (i + 1) % 500 == 0:
                print(f"   Generated {i + 1:,} posts...")
        
        df = pd.DataFrame(social_posts)
        
        print(f"✅ Generated {len(df):,} comprehensive PDRM social media posts")
        print(f"   - Platforms: {list(df['platform'].value_counts().to_dict().keys())}")
        print(f"   - States covered: {len(df['state'].unique())}")
        print(f"   - Sentiment distribution: {dict(df['sentiment'].value_counts())}")
        print(f"   - Category distribution: {dict(df['category'].value_counts())}")
        
        return df
    
    def save_dataset_with_metadata(self, df: pd.DataFrame, filename_prefix: str = "pdrm_social_data"):
        """Save dataset with comprehensive metadata"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save main dataset
        data_filename = f"{filename_prefix}.csv"
        df.to_csv(data_filename, index=False)
        
        # Create comprehensive metadata
        metadata = {
            'generated_at': datetime.now().isoformat(),
            'total_posts': len(df),
            'date_range': {
                'start': df['timestamp'].min(),
                'end': df['timestamp'].max()
            },
            'platforms': list(df['platform'].value_counts().to_dict().keys()),
            'platform_distribution': {k: int(v) for k, v in df['platform'].value_counts().items()},
            'states_covered': list(df['state'].unique()),
            'total_states': len(df['state'].unique()),
            'sentiment_distribution': {k: int(v) for k, v in df['sentiment'].value_counts().items()},
            'category_distribution': {k: int(v) for k, v in df['category'].value_counts().items()},
            'user_type_distribution': {k: int(v) for k, v in df['user_type'].value_counts().items()},
            'engagement_stats': {
                'avg_likes': float(df['likes'].mean()),
                'avg_shares': float(df['shares'].mean()),
                'avg_comments': float(df['comments'].mean()),
                'total_engagement': int(df['engagement_score'].sum())
            },
            'data_quality': {
                'completeness': float((df.count().sum() / (len(df) * len(df.columns))) * 100),
                'unique_users': len(df['username'].unique()),
                'avg_post_length': float(df['content'].str.len().mean())
            },
            'generation_config': {
                'total_malaysian_states': len(self.malaysian_locations),
                'content_categories': list(self.pdrm_content_templates.keys()),
                'user_profile_types': list(self.user_profiles.keys())
            }
        }
        
        # Save metadata
        metadata_filename = f"{filename_prefix.replace('.csv', '')}_metadata.json"
        with open(metadata_filename, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)
        
        print(f"\n📄 Dataset saved:")
        print(f"   - Data: {data_filename}")
        print(f"   - Metadata: {metadata_filename}")
        
        return data_filename, metadata_filename

def generate_comprehensive_pdrm_dataset():
    """Main function to generate comprehensive PDRM dataset"""
    generator = ComprehensivePDRMDataGenerator()
    
    # Generate comprehensive dataset
    df = generator.generate_comprehensive_dataset(num_posts=2500)
    
    # Save with metadata
    data_file, metadata_file = generator.save_dataset_with_metadata(df)
    
    print(f"\n🎉 Comprehensive PDRM social media dataset generation completed!")
    print(f"   Ready for ML training and analytics dashboard")
    
    return df

if __name__ == "__main__":
    generate_comprehensive_pdrm_dataset()