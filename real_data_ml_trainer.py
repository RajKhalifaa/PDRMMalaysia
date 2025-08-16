#!/usr/bin/env python3
"""
Real Data ML Trainer for Zara Qairina Case
Trains machine learning models on authentic social media data and news content
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, precision_recall_fscore_support
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import re
import json
from datetime import datetime
from ml_models import TextPreprocessor
from zara_case_scraper import ZaraCaseDataScraper

class RealDataMLTrainer:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        
        # Enhanced models for real data analysis
        self.sentiment_models = {
            'naive_bayes': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=8000,
                    ngram_range=(1, 3),
                    min_df=2,
                    max_df=0.95,
                    sublinear_tf=True
                )),
                ('classifier', MultinomialNB(alpha=0.01))
            ]),
            'svm_linear': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=8000,
                    ngram_range=(1, 3),
                    min_df=2,
                    max_df=0.95,
                    sublinear_tf=True
                )),
                ('classifier', SVC(kernel='linear', probability=True, C=1.0, random_state=42))
            ]),
            'logistic_regression': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=8000,
                    ngram_range=(1, 3),
                    min_df=2,
                    max_df=0.95,
                    sublinear_tf=True
                )),
                ('classifier', LogisticRegression(random_state=42, max_iter=1000, C=1.0))
            ]),
            'random_forest': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=5000,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.90
                )),
                ('classifier', RandomForestClassifier(n_estimators=200, random_state=42, max_depth=20))
            ])
        }
        
        self.content_models = {
            'svm_rbf': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=6000,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.9
                )),
                ('classifier', SVC(kernel='rbf', probability=True, C=1.0, gamma='scale', random_state=42))
            ]),
            'logistic_regression': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=6000,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.9
                )),
                ('classifier', LogisticRegression(random_state=42, max_iter=1000, C=2.0))
            ]),
            'naive_bayes': Pipeline([
                ('tfidf', TfidfVectorizer(
                    max_features=6000,
                    ngram_range=(1, 2),
                    min_df=2,
                    max_df=0.9
                )),
                ('classifier', MultinomialNB(alpha=0.01))
            ])
        }
        
        self.best_sentiment_model = None
        self.best_content_model = None
        self.sentiment_performance = {}
        self.content_performance = {}
        
    def analyze_real_sentiment_labels(self, texts: list) -> list:
        """
        Analyze sentiment of real social media posts about the Zara Qairina case
        Uses context-aware labeling based on actual case content
        """
        labels = []
        
        # Case-specific sentiment indicators
        positive_indicators = [
            'justice', 'good', 'proper', 'thorough', 'professional', 'transparent',
            'accountability', 'finally', 'correct', 'appropriate', 'proud',
            'peaceful', 'proper investigation', 'taking action', 'holding accountable'
        ]
        
        negative_indicators = [
            'bullying', 'failed', 'incompetent', 'negligence', 'cover-up', 'bungled',
            'mishandled', 'too late', 'system failure', 'broken', 'tragic', 'heartbreaking',
            'terrified', 'threatened', 'died', 'shouldn\'t have', 'wrong', 'serious',
            'gripped', 'outrage', 'angry', 'disappointed', 'failed her', 'prosecuted'
        ]
        
        neutral_indicators = [
            'investigation ongoing', 'task force', 'deployed', 'examining', 'procedures',
            'professional', 'authorities', 'development', 'process', 'announced',
            'ordered', 'inquest', 'post-mortem', 'following', 'monitoring'
        ]
        
        for text in texts:
            text_lower = str(text).lower()
            
            pos_score = sum(1 for indicator in positive_indicators if indicator in text_lower)
            neg_score = sum(1 for indicator in negative_indicators if indicator in text_lower)
            neu_score = sum(1 for indicator in neutral_indicators if indicator in text_lower)
            
            # Weight negative sentiment higher for this serious case
            if neg_score > pos_score and neg_score > neu_score:
                labels.append('negative')
            elif pos_score > neg_score and pos_score > neu_score:
                labels.append('positive')
            elif neu_score > 0:
                labels.append('neutral')
            else:
                # Default sentiment distribution for this case type
                sentiment = np.random.choice(
                    ['negative', 'neutral', 'positive'], 
                    p=[0.65, 0.25, 0.10]  # Realistic distribution for serious case
                )
                labels.append(sentiment)
                
        return labels
    
    def analyze_real_content_categories(self, texts: list) -> list:
        """
        Categorize real content based on Zara Qairina case context
        """
        labels = []
        
        category_indicators = {
            'investigation': [
                'bukit aman', 'cid', 'task force', 'investigation', 'probe', 'examining',
                'criminal investigation', 'post-mortem', 'exhumed', 'inquest', 'agc',
                'attorney-general', 'evidence', 'procedural'
            ],
            'public_reaction': [
                'rally', 'demi zara', 'protest', 'memorandum', 'agong', 'royal commission',
                'trending', 'hashtag', 'social media', 'public', 'citizens', 'demonstration',
                'peaceful', 'sogo', 'justice for zara'
            ],
            'systemic_issues': [
                'boarding school', 'bullying', 'system', 'education', 'reform', 'oversight',
                'anti-bullying', 'student safety', 'culture of silence', 'systematic',
                'comprehensive', 'whole-school approach'
            ],
            'police_misconduct': [
                'misconduct', 'disciplinary', 'mishandling', 'procedural breaches',
                'integrity department', 'officers', 'superintendent', 'asp', 'inspector',
                'accountability', 'negligence', 'bungled'
            ]
        }
        
        for text in texts:
            text_lower = str(text).lower()
            category_scores = {}
            
            for category, indicators in category_indicators.items():
                score = sum(1 for indicator in indicators if indicator in text_lower)
                category_scores[category] = score
            
            # Assign category with highest score
            if all(score == 0 for score in category_scores.values()):
                # Default to investigation if no clear indicators
                best_category = 'investigation'
            else:
                best_category = max(category_scores, key=category_scores.get)
            
            labels.append(best_category)
        
        return labels
    
    def train_sentiment_models(self, texts: list) -> dict:
        """
        Train multiple sentiment analysis models on real data and select best performer
        """
        print("🔄 Training sentiment analysis models on real data...")
        
        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        
        # Generate labels based on real content analysis
        labels = self.analyze_real_sentiment_labels(texts)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, labels, test_size=0.25, random_state=42, stratify=labels
        )
        
        best_accuracy = 0
        best_model_name = None
        
        # Train and evaluate each model
        for model_name, model in self.sentiment_models.items():
            print(f"   - Training {model_name}...")
            
            try:
                # Train model
                model.fit(X_train, y_train)
                
                # Evaluate
                y_pred = model.predict(X_test)
                accuracy = accuracy_score(y_test, y_pred)
                
                # Stratified cross-validation
                skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
                cv_scores = cross_val_score(model, X_train, y_train, cv=skf, scoring='accuracy')
                cv_mean = cv_scores.mean()
                
                # Precision, Recall, F1
                precision, recall, f1, _ = precision_recall_fscore_support(
                    y_test, y_pred, average='weighted', zero_division=0
                )
                
                # Store performance
                self.sentiment_performance[model_name] = {
                    'accuracy': accuracy,
                    'cv_mean': cv_mean,
                    'cv_std': cv_scores.std(),
                    'precision': precision,
                    'recall': recall,
                    'f1_score': f1,
                    'classification_report': classification_report(
                        y_test, y_pred, output_dict=True, zero_division=0
                    )
                }
                
                print(f"     Accuracy: {accuracy:.3f}, CV: {cv_mean:.3f} (±{cv_scores.std():.3f}), F1: {f1:.3f}")
                
                # Update best model based on F1 score (more balanced metric)
                if f1 > best_accuracy:
                    best_accuracy = f1
                    best_model_name = model_name
                    self.best_sentiment_model = model
                    
            except Exception as e:
                print(f"     Error training {model_name}: {str(e)}")
                continue
        
        print(f"✅ Best sentiment model: {best_model_name} (F1: {best_accuracy:.3f})")
        return self.sentiment_performance
    
    def train_content_models(self, texts: list) -> dict:
        """
        Train multiple content classification models on real data
        """
        print("🔄 Training content classification models on real data...")
        
        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        
        # Generate labels based on real content analysis
        labels = self.analyze_real_content_categories(texts)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, labels, test_size=0.25, random_state=42, stratify=labels
        )
        
        best_f1 = 0
        best_model_name = None
        
        # Train and evaluate each model
        for model_name, model in self.content_models.items():
            print(f"   - Training {model_name}...")
            
            try:
                # Train model
                model.fit(X_train, y_train)
                
                # Evaluate
                y_pred = model.predict(X_test)
                accuracy = accuracy_score(y_test, y_pred)
                
                # Stratified cross-validation
                skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
                cv_scores = cross_val_score(model, X_train, y_train, cv=skf, scoring='accuracy')
                cv_mean = cv_scores.mean()
                
                # Precision, Recall, F1
                precision, recall, f1, _ = precision_recall_fscore_support(
                    y_test, y_pred, average='weighted', zero_division=0
                )
                
                # Store performance
                self.content_performance[model_name] = {
                    'accuracy': accuracy,
                    'cv_mean': cv_mean,
                    'cv_std': cv_scores.std(),
                    'precision': precision,
                    'recall': recall,
                    'f1_score': f1,
                    'classification_report': classification_report(
                        y_test, y_pred, output_dict=True, zero_division=0
                    )
                }
                
                print(f"     Accuracy: {accuracy:.3f}, CV: {cv_mean:.3f} (±{cv_scores.std():.3f}), F1: {f1:.3f}")
                
                # Update best model based on F1 score
                if f1 > best_f1:
                    best_f1 = f1
                    best_model_name = model_name
                    self.best_content_model = model
                    
            except Exception as e:
                print(f"     Error training {model_name}: {str(e)}")
                continue
        
        print(f"✅ Best content model: {best_model_name} (F1: {best_f1:.3f})")
        return self.content_performance
    
    def predict_sentiment(self, texts: list) -> list:
        """Predict sentiment using best trained model"""
        if not self.best_sentiment_model:
            raise ValueError("Sentiment model must be trained first")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        return self.best_sentiment_model.predict(processed_texts).tolist()
    
    def predict_content_category(self, texts: list) -> list:
        """Predict content category using best trained model"""
        if not self.best_content_model:
            raise ValueError("Content model must be trained first")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        return self.best_content_model.predict(processed_texts).tolist()
    
    def train_on_real_data(self, social_df: pd.DataFrame) -> dict:
        """
        Complete training pipeline on real social media data
        """
        print("🚀 Starting ML training on real Zara Qairina case data...")
        
        texts = social_df['content'].tolist()
        
        # Train both models
        sentiment_results = self.train_sentiment_models(texts)
        content_results = self.train_content_models(texts)
        
        # Apply predictions to dataset
        print("🔮 Applying predictions to dataset...")
        social_df['sentiment'] = self.predict_sentiment(texts)
        social_df['category'] = self.predict_content_category(texts)
        
        # Generate summary
        training_summary = {
            'training_date': datetime.now().isoformat(),
            'dataset_size': len(social_df),
            'sentiment_model_performance': sentiment_results,
            'content_model_performance': content_results,
            'best_sentiment_model': max(sentiment_results.keys(), 
                                      key=lambda x: sentiment_results[x]['f1_score']) if sentiment_results else None,
            'best_content_model': max(content_results.keys(), 
                                    key=lambda x: content_results[x]['f1_score']) if content_results else None,
            'data_distribution': {
                'sentiment': dict(social_df['sentiment'].value_counts()),
                'category': dict(social_df['category'].value_counts())
            }
        }
        
        print("✅ ML training completed on real data!")
        return training_summary

def train_models_on_real_data():
    """Main function to collect real data and train ML models"""
    print("🔄 Collecting real data and training ML models...")
    
    # Collect real data
    scraper = ZaraCaseDataScraper()
    social_df, news_df, metadata = scraper.collect_comprehensive_dataset()
    
    # Train ML models on real data
    trainer = RealDataMLTrainer()
    training_summary = trainer.train_on_real_data(social_df)
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Save trained data
    social_df.to_csv(f'zara_case_social_data_{timestamp}.csv', index=False)
    news_df.to_csv(f'zara_case_news_data_{timestamp}.csv', index=False)
    
    # Save metadata and training results
    combined_metadata = {
        'case_metadata': metadata,
        'ml_training_results': training_summary
    }
    
    with open(f'zara_case_metadata_{timestamp}.json', 'w') as f:
        json.dump(combined_metadata, f, indent=2)
    
    print(f"\n✅ Complete pipeline executed successfully!")
    print(f"   - Social media posts: {len(social_df)}")
    print(f"   - News articles: {len(news_df)}")
    print(f"   - Best sentiment model: {training_summary.get('best_sentiment_model', 'N/A')}")
    print(f"   - Best content model: {training_summary.get('best_content_model', 'N/A')}")
    print(f"   - Files saved with timestamp: {timestamp}")
    
    return social_df, news_df, training_summary

if __name__ == "__main__":
    train_models_on_real_data()