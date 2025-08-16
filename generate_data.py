#!/usr/bin/env python3
"""
PDRM Social Media Data Generation Script
Generates realistic Malaysian social media data for PDRM analytics demo
"""

import pandas as pd
from data_generator import SocialMediaDataGenerator
from ml_models import SentimentAnalyzer, ContentClassifier
import json
from datetime import datetime

def generate_and_save_data():
    """Generate comprehensive PDRM social media data and save to files"""
    print("🔄 Generating realistic PDRM social media data...")
    
    # Initialize generator
    generator = SocialMediaDataGenerator()
    
    # Generate comprehensive dataset (2000 posts)
    print("📊 Creating social media posts...")
    social_data = generator.generate_comprehensive_dataset(num_posts=2000)
    
    # Initialize ML models
    print("🤖 Training machine learning models...")
    sentiment_analyzer = SentimentAnalyzer()
    content_classifier = ContentClassifier()
    
    # Prepare training data
    texts = social_data['content'].tolist()
    
    # Train models
    print("   - Training sentiment analysis model...")
    sentiment_accuracy = sentiment_analyzer.train(texts)
    
    print("   - Training content classification model...")
    content_accuracy = content_classifier.train(texts)
    
    # Apply predictions to dataset
    print("🔮 Applying ML predictions...")
    social_data['sentiment'] = sentiment_analyzer.predict(texts)
    social_data['category'] = content_classifier.predict(texts)
    
    # Generate additional analytics
    print("📈 Generating analytics metadata...")
    
    # Add priority scores and trending topics
    trending_topics = generator.add_trending_topics(social_data)
    
    # Create metadata
    metadata = {
        'generated_at': datetime.now().isoformat(),
        'total_posts': len(social_data),
        'date_range': {
            'start': social_data['timestamp'].min(),
            'end': social_data['timestamp'].max()
        },
        'platforms': social_data['platform'].value_counts().to_dict(),
        'sentiment_distribution': social_data['sentiment'].value_counts().to_dict(),
        'category_distribution': social_data['category'].value_counts().to_dict(),
        'model_performance': {
            'sentiment_accuracy': sentiment_accuracy,
            'content_accuracy': content_accuracy
        },
        'trending_topics': trending_topics
    }
    
    # Save data
    print("💾 Saving data files...")
    social_data.to_csv('pdrm_social_data.csv', index=False, encoding='utf-8')
    
    with open('pdrm_data_metadata.json', 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Successfully generated {len(social_data)} social media posts")
    print(f"   - Sentiment model accuracy: {sentiment_accuracy:.1%}")
    print(f"   - Content classification accuracy: {content_accuracy:.1%}")
    print(f"   - Data saved to: pdrm_social_data.csv")
    print(f"   - Metadata saved to: pdrm_data_metadata.json")
    
    return social_data, metadata

if __name__ == "__main__":
    data, metadata = generate_and_save_data()
    
    # Display summary
    print("\n📊 Dataset Summary:")
    print(f"   Total posts: {len(data)}")
    print(f"   Date range: {metadata['date_range']['start'][:10]} to {metadata['date_range']['end'][:10]}")
    print(f"   Platforms: {', '.join(metadata['platforms'].keys())}")
    print(f"   Sentiment: {metadata['sentiment_distribution']}")
    print(f"   Categories: {metadata['category_distribution']}")