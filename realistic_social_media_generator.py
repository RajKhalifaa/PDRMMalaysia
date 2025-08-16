#!/usr/bin/env python3
"""
Realistic Social Media Analytics Generator
Generates realistic social media reactions to real Malaysian news
"""

import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta
from typing import List, Dict
import json

class RealisticSocialMediaGenerator:
    def __init__(self):
        self.platforms = ['X', 'Facebook', 'Instagram', 'TikTok']
        
        # Malaysian-specific usernames and patterns
        self.username_patterns = [
            'malaysian_citizen_{}',
            'kl_resident_{}',
            'concerned_parent_{}',
            'rakyat_malaysia_{}',
            'bangsa_malaysia_{}',
            'my_voice_{}',
            'justice_seeker_{}',
            'proud_malaysian_{}',
            'malaysia_first_{}',
            'unity_malaysia_{}'
        ]
        
        # Response templates based on news categories
        self.reaction_templates = {
            'Politics': {
                'positive': [
                    "Good leadership decision by the government",
                    "Finally some positive political development in Malaysia",
                    "This is the kind of governance Malaysia needs",
                    "Proud of our leaders for taking action",
                    "Transparent government = better Malaysia 🇲🇾"
                ],
                'negative': [
                    "Another political drama in Malaysia",
                    "When will Malaysian politicians focus on rakyat?",
                    "Disappointed with this political development",
                    "Politicians talk only, no action for people",
                    "Malaysia deserves better political leadership"
                ],
                'neutral': [
                    "Political development continues to unfold",
                    "Monitoring this political situation closely",
                    "Important political news for Malaysia",
                    "Political process ongoing in Parliament"
                ]
            },
            'Crime & Law Enforcement': {
                'positive': [
                    "Excellent work by PDRM! Keep Malaysia safe 👮‍♂️",
                    "Good job law enforcement agencies",
                    "Finally criminals getting caught properly",
                    "PDRM working hard to protect rakyat",
                    "Justice system working as it should",
                    "Proper investigation by authorities shows professionalism"
                ],
                'negative': [
                    "Crime rate in Malaysia getting serious",
                    "Why so much crime happening lately?",
                    "PDRM need to work harder to prevent crime",
                    "Criminals getting bolder in Malaysia",
                    "Safety concerns for ordinary Malaysians",
                    "Law enforcement could have acted sooner"
                ],
                'neutral': [
                    "PDRM investigation ongoing in this case",
                    "Authorities working on this criminal matter",
                    "Legal process continuing for this case",
                    "Investigation developments being monitored"
                ]
            },
            'Education': {
                'positive': [
                    "Good initiative for Malaysian education system",
                    "Children's safety should always come first",
                    "Education Ministry taking right steps",
                    "Proud of reforms to protect our students",
                    "Better education system for Malaysia's future"
                ],
                'negative': [
                    "Education system in Malaysia needs major reform",
                    "How can we let children suffer in schools?",
                    "Boarding school system needs complete overhaul",
                    "Students' safety should be government priority",
                    "Too many problems in Malaysian schools",
                    "Parents worried about sending kids to school"
                ],
                'neutral': [
                    "Education reforms being implemented gradually",
                    "Ministry working on education improvements",
                    "Policy changes affecting Malaysian schools",
                    "Education developments worth monitoring"
                ]
            },
            'Economy': {
                'positive': [
                    "Good news for Malaysian economy! 📈",
                    "Economic growth benefits all Malaysians",
                    "Ringgit getting stronger is good sign",
                    "Malaysia's economy showing resilience",
                    "Export performance helping the country"
                ],
                'negative': [
                    "Economic challenges affecting ordinary people",
                    "Cost of living still high for most Malaysians",
                    "Economic benefits not reaching average rakyat",
                    "Inflation making life difficult for families",
                    "Economic recovery too slow for common people"
                ],
                'neutral': [
                    "Economic indicators showing mixed results",
                    "Malaysia's economic performance being monitored",
                    "Economic data reflects current market conditions",
                    "Various factors affecting national economy"
                ]
            },
            'Health': {
                'positive': [
                    "Good healthcare initiatives for Malaysia",
                    "Health Ministry taking right actions",
                    "Medical improvements benefit all Malaysians",
                    "Healthcare system getting better gradually",
                    "Public health measures are important"
                ],
                'negative': [
                    "Healthcare system still needs major improvements",
                    "Medical costs too high for average Malaysians",
                    "Public healthcare facing many challenges",
                    "Health services not reaching rural areas properly",
                    "Government must invest more in public health"
                ],
                'neutral': [
                    "Healthcare policies being reviewed by authorities",
                    "Medical developments affecting Malaysian public",
                    "Health ministry implementing new measures",
                    "Public health situation requires monitoring"
                ]
            },
            'Social Issues': {
                'positive': [
                    "Malaysians coming together for good cause 🤝",
                    "Unity among Malaysians is our strength",
                    "Peaceful demonstration shows mature democracy",
                    "Civil society working for positive change",
                    "Social awareness improving in Malaysia"
                ],
                'negative': [
                    "Social issues dividing Malaysian society",
                    "Why can't we solve these problems peacefully?",
                    "Racial/religious tensions concerning for Malaysia",
                    "Social problems need immediate government attention",
                    "Community issues affecting national harmony"
                ],
                'neutral': [
                    "Social developments happening across Malaysia",
                    "Community issues being addressed by authorities",
                    "Social movements gaining attention nationally",
                    "Civil society engaging with important issues"
                ]
            },
            'General News': {
                'positive': [
                    "Positive development for Malaysia",
                    "Good news worth sharing with everyone",
                    "Malaysia moving in right direction",
                    "Encouraging developments for the country"
                ],
                'negative': [
                    "Concerning development for Malaysia",
                    "This situation needs serious attention",
                    "Problems like this affect all Malaysians",
                    "Government action needed on this issue"
                ],
                'neutral': [
                    "Important news development for Malaysia",
                    "Situation continues to develop",
                    "Monitoring this development closely",
                    "News worth following for updates"
                ]
            }
        }
        
    def generate_realistic_username(self) -> str:
        """Generate realistic Malaysian social media username"""
        pattern = random.choice(self.username_patterns)
        number = random.randint(1, 9999)
        return pattern.format(number)
    
    def determine_sentiment_distribution(self, category: str, title: str) -> Dict:
        """
        Determine realistic sentiment distribution based on news type
        """
        title_lower = title.lower()
        
        # Adjust sentiment based on news content
        if any(keyword in title_lower for keyword in ['corruption', 'arrest', 'crime', 'scandal']):
            return {'negative': 0.70, 'neutral': 0.20, 'positive': 0.10}
        elif any(keyword in title_lower for keyword in ['bullying', 'death', 'tragedy', 'victim']):
            return {'negative': 0.85, 'neutral': 0.12, 'positive': 0.03}
        elif any(keyword in title_lower for keyword in ['reform', 'improvement', 'success', 'growth']):
            return {'negative': 0.20, 'neutral': 0.30, 'positive': 0.50}
        elif category == 'Politics':
            return {'negative': 0.50, 'neutral': 0.35, 'positive': 0.15}
        elif category == 'Crime & Law Enforcement':
            return {'negative': 0.45, 'neutral': 0.30, 'positive': 0.25}
        elif category == 'Education':
            return {'negative': 0.40, 'neutral': 0.35, 'positive': 0.25}
        elif category == 'Economy':
            return {'negative': 0.35, 'neutral': 0.40, 'positive': 0.25}
        else:
            return {'negative': 0.40, 'neutral': 0.35, 'positive': 0.25}
    
    def calculate_post_engagement(self, platform: str, sentiment: str) -> Dict:
        """Calculate realistic engagement metrics per post"""
        base_engagement = {
            'X': random.randint(5, 500),
            'Facebook': random.randint(10, 800),
            'Instagram': random.randint(20, 1200),
            'TikTok': random.randint(50, 2000)
        }
        
        engagement = base_engagement.get(platform, 100)
        
        # Negative sentiment gets more engagement (people react more to controversy)
        if sentiment == 'negative':
            engagement = int(engagement * 1.4)
        elif sentiment == 'positive':
            engagement = int(engagement * 0.8)
        
        # Calculate likes, shares, comments based on platform behavior
        if platform == 'X':
            likes = int(engagement * 0.6)
            shares = int(engagement * 0.3)  # Retweets
            comments = int(engagement * 0.1)
        elif platform == 'Facebook':
            likes = int(engagement * 0.7)
            shares = int(engagement * 0.2)
            comments = int(engagement * 0.1)
        elif platform == 'Instagram':
            likes = int(engagement * 0.8)
            shares = int(engagement * 0.1)  # Story shares
            comments = int(engagement * 0.1)
        else:  # TikTok
            likes = int(engagement * 0.75)
            shares = int(engagement * 0.15)
            comments = int(engagement * 0.1)
        
        return {
            'engagement_score': engagement,
            'likes': likes,
            'shares': shares,
            'comments': comments
        }
    
    def generate_social_media_reactions(self, news_df: pd.DataFrame, posts_per_article: int = 25) -> pd.DataFrame:
        """
        Generate realistic social media reactions to real Malaysian news
        """
        print(f"🔄 Generating realistic social media reactions to {len(news_df)} news articles...")
        
        social_posts = []
        
        for _, news in news_df.iterrows():
            category = news.get('category', 'General News')
            title = news.get('title', '')
            
            # Determine sentiment distribution for this news
            sentiment_weights = self.determine_sentiment_distribution(category, title)
            
            # Generate reactions for this article
            num_posts = posts_per_article
            # High-engagement news gets more posts
            if any(keyword in title.lower() for keyword in ['zara', 'corruption', 'arrest', 'bukit aman']):
                num_posts = int(posts_per_article * 1.5)
            
            for i in range(num_posts):
                platform = random.choice(self.platforms)
                
                # Select sentiment based on realistic distribution
                sentiment = random.choices(
                    list(sentiment_weights.keys()),
                    weights=list(sentiment_weights.values()),
                    k=1
                )[0]
                
                # Generate content based on category and sentiment
                if category in self.reaction_templates and sentiment in self.reaction_templates[category]:
                    content_options = self.reaction_templates[category][sentiment]
                    content = random.choice(content_options)
                    
                    # Add some variation to avoid repetition
                    if random.random() < 0.3:  # 30% chance to add Malaysian context
                        if sentiment == 'negative':
                            content += " Malaysia boleh do better than this!"
                        elif sentiment == 'positive':
                            content += " Malaysia Boleh! 🇲🇾"
                        else:
                            content += " Hope for the best for Malaysia."
                else:
                    # Fallback content
                    content = f"Following this {category.lower()} development closely."
                
                # Generate engagement metrics
                engagement_data = self.calculate_post_engagement(platform, sentiment)
                
                # Create realistic timestamp (within last few days)
                news_time = pd.to_datetime(news.get('published_at', datetime.now()))
                post_time = news_time + timedelta(
                    hours=random.randint(0, 48),  # Posts within 48 hours of news
                    minutes=random.randint(0, 59)
                )
                
                social_posts.append({
                    'post_id': f"{platform.lower()}_{random.randint(100000, 999999)}",
                    'platform': platform,
                    'content': content,
                    'timestamp': post_time.isoformat(),
                    'location': news.get('location', 'Malaysia'),
                    'news_title': title,
                    'news_category': category,
                    'news_url': news.get('url', ''),
                    'sentiment': sentiment,
                    'username': self.generate_realistic_username(),
                    'verified': random.choices([True, False], weights=[0.02, 0.98], k=1)[0],
                    'followers': random.randint(50, 15000),
                    'user_type': random.choices(
                        ['individual', 'organization', 'public_figure'], 
                        weights=[0.92, 0.06, 0.02], k=1
                    )[0],
                    **engagement_data
                })
        
        social_df = pd.DataFrame(social_posts)
        print(f"✅ Generated {len(social_df)} realistic social media posts")
        
        return social_df
    
    def add_trending_hashtags(self, social_df: pd.DataFrame) -> pd.DataFrame:
        """Add relevant trending hashtags to posts"""
        
        hashtag_mapping = {
            'Politics': ['#MalaysianPolitics', '#Parliament', '#Malaysia'],
            'Crime & Law Enforcement': ['#PDRM', '#JusticeForAll', '#LawAndOrder', '#Malaysia'],
            'Education': ['#MalaysianEducation', '#StudentSafety', '#EducationReform'],
            'Economy': ['#MalaysianEconomy', '#Ringgit', '#EconomicGrowth'],
            'Health': ['#PublicHealth', '#Healthcare', '#Malaysia'],
            'Social Issues': ['#Unity', '#SocialJustice', '#MalaysiaBoleh']
        }
        
        # Add hashtags to 30% of posts
        for idx, row in social_df.iterrows():
            if random.random() < 0.3:
                category = row.get('news_category', 'General News')
                hashtags = hashtag_mapping.get(category, ['#Malaysia'])
                selected_hashtags = random.sample(hashtags, min(2, len(hashtags)))
                social_df.at[idx, 'content'] += ' ' + ' '.join(selected_hashtags)
        
        return social_df

    def generate_realistic_social_data(self, news_df: pd.DataFrame) -> pd.DataFrame:
        """Main method to generate realistic social media data"""
        social_df = self.generate_social_media_reactions(news_df)
        social_df = self.add_trending_hashtags(social_df)
        return social_df

def generate_realistic_social_data(news_df: pd.DataFrame) -> pd.DataFrame:
    """Main function to generate realistic social media data"""
    generator = RealisticSocialMediaGenerator()
    social_df = generator.generate_realistic_social_data(news_df)
    
    # Save data
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f'realistic_social_media_{timestamp}.csv'
    social_df.to_csv(filename, index=False)
    
    print(f"\n📱 Realistic social media generation completed!")
    print(f"   - Total posts: {len(social_df)}")
    print(f"   - Platforms: {list(social_df['platform'].unique())}")
    print(f"   - Sentiment distribution: {dict(social_df['sentiment'].value_counts())}")
    print(f"   - Saved to: {filename}")
    
    return social_df

if __name__ == "__main__":
    # Example usage
    print("This module generates realistic social media data based on real news")
    print("Import and use generate_realistic_social_data(news_df) function")