#!/usr/bin/env python3
"""
Train ML Models for PDRM Social Media Analytics
Train both sentiment analysis and content classification models and save them
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import pandas as pd
import pickle
from datetime import datetime
from src.enhanced_ml_models import EnhancedSentimentAnalyzer, EnhancedContentClassifier


def train_and_save_models():
    """Train and save ML models using the generated dataset"""
    print("🚀 Starting ML model training for PDRM social media analytics...")
    print("=" * 60)

    try:
        # Load the generated dataset
        print("📊 Loading dataset...")
        df = pd.read_csv("pdrm_social_data.csv")
        print(f"   ✓ Loaded {len(df):,} posts with {len(df.columns)} features")

        # Check the categories in the data
        if "category" in df.columns:
            print(f"   📂 Categories found: {list(df['category'].unique())}")
            print(f"   📈 Category distribution: {dict(df['category'].value_counts())}")
        else:
            print("   ⚠️ No 'category' column found in dataset")

        # Prepare training texts
        texts = df["content"].tolist()
        print(f"   📝 Extracted {len(texts):,} text samples for training")

        print("\n" + "=" * 60)
        print("🧠 TRAINING SENTIMENT ANALYSIS MODEL")
        print("=" * 60)

        # Train sentiment analyzer
        sentiment_analyzer = EnhancedSentimentAnalyzer()
        sentiment_analyzer.train_with_comprehensive_evaluation(texts)

        # Save sentiment model
        with open("sentiment_model.pkl", "wb") as f:
            pickle.dump(sentiment_analyzer, f)
        print("   💾 Sentiment analysis model saved as 'sentiment_model.pkl'")

        print("\n" + "=" * 60)
        print("🏷️  TRAINING CONTENT CLASSIFICATION MODEL")
        print("=" * 60)

        # Train content classifier
        content_classifier = EnhancedContentClassifier()
        content_classifier.train_with_comprehensive_evaluation(texts)

        # Save content model
        with open("content_model.pkl", "wb") as f:
            pickle.dump(content_classifier, f)
        print("   💾 Content classification model saved as 'content_model.pkl'")

        print("\n" + "=" * 60)
        print("✅ MODEL TRAINING COMPLETED SUCCESSFULLY!")
        print("=" * 60)

        # Test the models
        print("\n🧪 Testing models with sample predictions...")
        test_texts = [
            "PDRM response time very slow in Kuala Lumpur. Please improve!",
            "Thank you PDRM officers for being helpful during accident at Johor Bahru",
            "PDRM roadblock at Petaling Jaya causing 30min delay this morning",
            "Can PDRM help with noise complaint in Shah Alam? Neighbour too loud!",
            "PDRM patrol car spotted at Penang this morning",
        ]

        print("\nSentiment Analysis Predictions:")
        sentiments = sentiment_analyzer.predict(test_texts)
        for i, (text, sentiment) in enumerate(zip(test_texts, sentiments)):
            print(f"   {i+1}. [{sentiment.upper()}] {text[:50]}...")

        print("\nContent Classification Predictions:")
        categories = content_classifier.predict(test_texts)
        for i, (text, category) in enumerate(zip(test_texts, categories)):
            print(f"   {i+1}. [{category.upper()}] {text[:50]}...")

        print(f"\n🎉 Models are ready for the PDRM analytics dashboard!")
        print(f"   📁 Files saved:")
        print(f"      - sentiment_model.pkl")
        print(f"      - content_model.pkl")
        print(f"   🚀 You can now run 'streamlit run app.py' to start the dashboard!")

        return True

    except FileNotFoundError:
        print("❌ Error: pdrm_social_data.csv not found!")
        print(
            "   Please run comprehensive_pdrm_data_generator.py first to generate the dataset."
        )
        return False

    except Exception as e:
        print(f"❌ Error during model training: {str(e)}")
        import traceback

        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = train_and_save_models()
    if success:
        exit(0)
    else:
        exit(1)
