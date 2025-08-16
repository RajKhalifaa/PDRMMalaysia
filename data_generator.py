import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker
import re

class SocialMediaDataGenerator:
    def __init__(self):
        self.fake = Faker('en_US')  # Use standard locale
        
        # PDRM-related keywords and contexts
        self.pdrm_keywords = [
            'PDRM', 'Polis DiRaja Malaysia', 'Royal Malaysia Police', 'polis',
            'Datuk Seri Razarudin', 'Bukit Aman', 'mata-mata', 'patrol',
            'roadblock', 'saman', 'ops', 'operasi', 'bantuan polis',
            'laporan polis', 'balai polis', 'IPD', 'IPK'
        ]
        
        # Comprehensive Malaysian locations - all states and major cities
        self.locations = [
            # Federal Territory of Kuala Lumpur
            'Kuala Lumpur', 'KLCC', 'Bukit Bintang', 'Bangsar', 'Mont Kiara', 'Cheras',
            'Kepong', 'Wangsa Maju', 'Setapak', 'Ampang', 'Sentul', 'Titiwangsa',
            
            # Federal Territory of Putrajaya
            'Putrajaya', 'Presint 1', 'Presint 8', 'Presint 14',
            
            # Federal Territory of Labuan
            'Labuan', 'Victoria', 'Layang-Layangan',
            
            # Selangor
            'Shah Alam', 'Petaling Jaya', 'Subang Jaya', 'Klang', 'Kajang', 'Puchong',
            'Damansara', 'Cyberjaya', 'Sepang', 'Rawang', 'Selayang', 'Gombak',
            'Hulu Langat', 'Kuala Selangor', 'Sabak Bernam', 'Hulu Selangor',
            
            # Johor
            'Johor Bahru', 'Iskandar Puteri', 'Kulai', 'Skudai', 'Pasir Gudang', 'Gelang Patah',
            'Muar', 'Batu Pahat', 'Pontian', 'Kluang', 'Segamat', 'Mersing', 'Kota Tinggi',
            
            # Penang
            'George Town', 'Bayan Lepas', 'Butterworth', 'Bukit Mertajam', 'Tanjung Tokong',
            'Jelutong', 'Air Itam', 'Balik Pulau', 'Kepala Batas', 'Nibong Tebal',
            
            # Perak
            'Ipoh', 'Taiping', 'Teluk Intan', 'Kuala Kangsar', 'Parit Buntar', 'Lumut',
            'Sitiawan', 'Batu Gajah', 'Kampar', 'Tanjong Malim', 'Gerik', 'Lenggong',
            
            # Kedah
            'Alor Setar', 'Sungai Petani', 'Kulim', 'Langkawi', 'Kubang Pasu', 'Padang Serai',
            'Baling', 'Yan', 'Pendang', 'Kuala Muda', 'Bandar Baharu',
            
            # Kelantan
            'Kota Bharu', 'Wakaf Che Yeh', 'Tanah Merah', 'Machang', 'Pasir Mas',
            'Tumpat', 'Bachok', 'Kuala Krai', 'Gua Musang', 'Jeli',
            
            # Terengganu
            'Kuala Terengganu', 'Kuantan', 'Chukai', 'Dungun', 'Marang', 'Besut',
            'Setiu', 'Hulu Terengganu', 'Kemaman',
            
            # Pahang
            'Kuantan', 'Temerloh', 'Bentong', 'Raub', 'Jerantut', 'Pekan', 'Kuala Lipis',
            'Cameron Highlands', 'Genting Highlands', 'Rompin', 'Bera',
            
            # Negeri Sembilan
            'Seremban', 'Port Dickson', 'Nilai', 'Bahau', 'Tampin', 'Kuala Pilah',
            'Rembau', 'Jelebu', 'Jempol',
            
            # Melaka
            'Melaka', 'Alor Gajah', 'Merlimau', 'Jasin', 'Masjid Tanah', 'Ayer Keroh',
            'Batu Berendam', 'Bukit Baru',
            
            # Perlis
            'Kangar', 'Arau', 'Padang Besar', 'Wang Kelian', 'Kuala Perlis',
            
            # Sabah
            'Kota Kinabalu', 'Sandakan', 'Tawau', 'Lahad Datu', 'Keningau', 'Beaufort',
            'Kudat', 'Semporna', 'Ranau', 'Papar', 'Tuaran', 'Penampang', 'Putatan',
            'Kota Marudu', 'Kunak', 'Tongod', 'Sipitang', 'Tenom', 'Kinabatangan',
            
            # Sarawak
            'Kuching', 'Miri', 'Sibu', 'Bintulu', 'Limbang', 'Sarikei', 'Sri Aman',
            'Kapit', 'Samarahan', 'Betong', 'Mukah', 'Marudi', 'Lawas', 'Daro',
            'Belaga', 'Tatau', 'Subis', 'Sebauh', 'Beluru', 'Kabong', 'Lingga',
            'Bukit Mabong', 'Dalat', 'Song', 'Julau', 'Pakan', 'Selangau', 'Tanjung Manis',
            'Kanowit', 'Lubok Antu'
        ]
        
        # Content templates for different categories - more realistic PDRM scenarios
        self.content_templates = {
            'complaint': [
                "Kenapa {location} punya polis lambat sangat respond? Dah 2 jam tunggu, emergency call tak jawab",
                "PDRM {location} service teruk betul, saman traffic je pandai tapi crime rate naik",
                "Polis patrol {location} mana? Pencuri masuk rumah 3 kali dah, takde tindakan pun",
                "Roadblock {location} jam teruk during rush hour, tak ada planning ke? Rakyat susah nak kerja",
                "Balai polis {location} attitude pekerja kurang baik, macam kita ni pengemis",
                "Report case kat {location} susah sangat, paperwork banyak tapi follow up takde",
                "PDRM {location} tak professional, sampai balai polis kena tunggu 1 jam baru ada orang layan",
                "Traffic light {location} rosak berbulan, polis tak buat apa2. Accident dah berapa kali",
                "Motorbike curi kat {location}, report polis tapi sampai sekarang tak jumpa. Sia2 je",
                "PDRM patrol {location} tak konsisten, area ni crime rate tinggi tapi jarang nampak polis"
            ],
            'compliment': [
                "Terima kasih PDRM {location} tolong case saya dengan sangat professional dan cekap",
                "Polis patrol {location} sangat helpful semalam tolong kemalangan, keep up the good work!",
                "PDRM response time excellent di {location}, dalam 10 minit dah sampai after call 999",
                "Good job PDRM {location}! Pencuri caught dalam 24 jam, very impressed dengan investigation",
                "Appreciate sangat polis {location} yang tolong masa accident haritu. Very kind and professional",
                "PDRM {location} buat kerja bagus control traffic jam during peak hours. Thank you!",
                "Salute to Sarjan Ahmad from {location} police station, very helpful and understanding",
                "PDRM cybercrime unit {location} helped recover my scammed money. Excellent service!",
                "Traffic polis {location} very fair and professional, explain violation clearly",
                "Community policing program {location} memang bagus, rasa safe dalam neighbourhood"
            ],
            'general': [
                "Nampak PDRM patrol {location} hari ni increase, good to see more police presence",
                "Ops PDRM {location} ongoing for raya season, traffic moving slow tapi safety first",
                "PDRM {location} roadblock check IC and license, make sure bawa documents lengkap",
                "Police station {location} quite busy today, probably because of the festival season",
                "PDRM announcement about new online reporting system for {location} district",
                "Crime prevention talk by PDRM {location} at community hall this weekend",
                "New police beat base opened in {location} to improve response time",
                "PDRM {location} recruiting new personnel, good opportunity for local youth",
                "Motorcycle convoy escort by PDRM {location} for VIP visit today",
                "PDRM K9 unit demonstration kat {location} mall, very interesting and educational"
            ],
            'incident': [
                "Breaking: Major 8-car accident at {location} highway, PDRM and bomba on scene",
                "PDRM {location} bust major drug trafficking syndicate, 12 arrested with RM2.3mil drugs",
                "Emergency: PDRM tactical unit responds to armed robbery at {location} bank",
                "PDRM {location} investigating fatal hit and run case, witnesses please come forward",
                "Security alert: PDRM increases patrol in {location} after series of break-ins",
                "PDRM {location} arrests cybercrime syndicate targeting elderly victims via phone scams",
                "High-speed chase by PDRM {location} ends with arrest of car theft suspect",
                "PDRM {location} recovers stolen luxury cars worth RM1.5mil in warehouse raid",
                "Domestic violence case {location}: PDRM reminds public that help is available 24/7",
                "PDRM {location} warns public about fake police officers scamming residents"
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
        """Generate realistic Malaysian user profile"""
        user_types = ['public', 'news_outlet', 'government', 'business', 'activist', 'community_leader']
        user_type = random.choice(user_types)
        
        malaysian_names = [
            'Ahmad', 'Siti', 'Muhammad', 'Nur', 'Ali', 'Fatimah', 'Lim', 'Tan', 'Wong', 'Lee',
            'Kumar', 'Devi', 'Raj', 'Priya', 'Sarah', 'Daniel', 'Michelle', 'Kevin', 'Emily', 'Ryan'
        ]
        
        if user_type == 'news_outlet':
            outlet_names = ['SinarHarian', 'BernamaNews', 'TheStarOnline', 'NST_Online', 'MalaysiaKini',
                          'FMTNews', 'AstroAwani', 'BuletiNTV3', 'TV1Malaysia', 'MetroDaily']
            username = random.choice(outlet_names)
            followers = random.randint(50000, 2000000)
        elif user_type == 'government':
            gov_accounts = ['PDRMsia', 'MyGovMalaysia', 'KKMPutrajaya', 'JPJMalaysia', 'MOHMalaysia',
                          'MBKLOfficial', 'SelangorGov', 'JohorGov', 'PenangGov', 'PerakGov']
            username = random.choice(gov_accounts)
            followers = random.randint(100000, 5000000)
        elif user_type == 'community_leader':
            username = f"{random.choice(malaysian_names)}_RT_{random.choice(['KL', 'PJ', 'JB', 'Ipoh', 'Penang'])}"
            followers = random.randint(500, 5000)
        elif user_type == 'business':
            business_types = ['Restaurant', 'Shop', 'Services', 'Clinic', 'Workshop', 'Store']
            username = f"{random.choice(malaysian_names)}{random.choice(business_types)}{random.randint(1, 999)}"
            followers = random.randint(100, 20000)
        else:  # public
            # Generate Malaysian-style usernames
            base_name = random.choice(malaysian_names).lower()
            variations = [
                f"{base_name}{random.randint(80, 99)}",
                f"{base_name}_{random.choice(['kl', 'my', 'msia', 'shah', 'jb'])}",
                f"{base_name}{random.randint(1990, 2005)}",
                f"mr_{base_name}", f"miss_{base_name}", f"{base_name}_official"
            ]
            username = random.choice(variations)
            followers = random.randint(50, 10000)
            
        return {
            'username': username,
            'followers': followers,
            'user_type': user_type,
            'verified': user_type in ['news_outlet', 'government'] and random.random() < 0.9
        }

    def generate_comprehensive_dataset(self, num_posts=2000):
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
