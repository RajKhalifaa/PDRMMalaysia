import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import re
import streamlit as st

class TextPreprocessor:
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
            
        try:
            nltk.data.find('tokenizers/punkt_tab')
        except LookupError:
            nltk.download('punkt_tab')
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords')
        
        # Initialize stemmer and stopwords
        self.stemmer = PorterStemmer()
        
        # Combine English and Malay stopwords
        english_stops = set(stopwords.words('english'))
        malay_stops = {
            'yang', 'dan', 'di', 'ke', 'dari', 'untuk', 'dengan', 'pada', 
            'dalam', 'ini', 'itu', 'adalah', 'akan', 'atau', 'juga', 'tidak',
            'ada', 'sudah', 'belum', 'bisa', 'dapat', 'harus', 'karena',
            'sangat', 'saja', 'jadi', 'kalau', 'kalo', 'udah', 'gak', 'ga'
        }
        self.stopwords = english_stops.union(malay_stops)
    
    def clean_text(self, text):
        """Clean and preprocess text"""
        if pd.isna(text):
            return ""
        
        text = str(text).lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
        
        # Remove mentions and hashtags symbols but keep the text
        text = re.sub(r'[@#]', '', text)
        
        # Remove special characters and numbers, keep only letters and spaces
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def tokenize_and_stem(self, text):
        """Tokenize and stem text"""
        text = self.clean_text(text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and stem
        tokens = [
            self.stemmer.stem(token) 
            for token in tokens 
            if token not in self.stopwords and len(token) > 2
        ]
        
        return ' '.join(tokens)

class SentimentAnalyzer:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=5000,
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.95
            )),
            ('classifier', MultinomialNB(alpha=0.1))
        ])
        self.is_trained = False
        self.label_mapping = {'positive': 2, 'neutral': 1, 'negative': 0}
        self.reverse_mapping = {v: k for k, v in self.label_mapping.items()}
    
    def generate_training_labels(self, texts):
        """Generate training labels based on content analysis"""
        labels = []
        
        # Positive indicators
        positive_keywords = [
            'terima kasih', 'thank you', 'bagus', 'good', 'excellent', 'helpful',
            'professional', 'appreciate', 'well done', 'great job', 'fantastic',
            'amazing', 'perfect', 'outstanding', 'brilliant', 'superb'
        ]
        
        # Negative indicators
        negative_keywords = [
            'lambat', 'slow', 'teruk', 'bad', 'awful', 'terrible', 'useless',
            'incompetent', 'worst', 'hate', 'angry', 'frustrated', 'disappointed',
            'pathetic', 'disgrace', 'shame', 'corrupt', 'unfair', 'biased'
        ]
        
        for text in texts:
            text_lower = str(text).lower()
            
            positive_score = sum(1 for keyword in positive_keywords if keyword in text_lower)
            negative_score = sum(1 for keyword in negative_keywords if keyword in text_lower)
            
            if positive_score > negative_score:
                labels.append('positive')
            elif negative_score > positive_score:
                labels.append('negative')
            else:
                # Additional rules for neutral classification
                if any(word in text_lower for word in ['roadblock', 'patrol', 'ops', 'announcement']):
                    labels.append('neutral')
                elif len(text_lower.split()) < 5:  # Very short posts tend to be neutral
                    labels.append('neutral')
                else:
                    # Random assignment for ambiguous cases with realistic distribution
                    labels.append(np.random.choice(['positive', 'negative', 'neutral'], 
                                                 p=[0.25, 0.35, 0.40]))
        
        return labels
    
    def train(self, texts):
        """Train the sentiment analysis model"""
        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        
        # Generate labels
        labels = self.generate_training_labels(texts)
        
        # Convert labels to numerical
        y = [self.label_mapping[label] for label in labels]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        accuracy = np.mean(y_pred == y_test)
        
        self.is_trained = True
        
        # Store training metrics
        self.training_accuracy = accuracy
        self.training_report = classification_report(
            y_test, y_pred, 
            target_names=['negative', 'neutral', 'positive'],
            output_dict=True
        )
        
        return accuracy
    
    def predict(self, texts):
        """Predict sentiment for texts"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        predictions = self.model.predict(processed_texts)
        
        return [self.reverse_mapping[pred] for pred in predictions]
    
    def predict_proba(self, texts):
        """Get prediction probabilities"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        probabilities = self.model.predict_proba(processed_texts)
        
        return probabilities

class ContentClassifier:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.model = Pipeline([
            ('tfidf', TfidfVectorizer(
                max_features=3000,
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.9
            )),
            ('classifier', SVC(kernel='linear', probability=True, random_state=42))
        ])
        self.is_trained = False
        self.categories = ['complaint', 'compliment', 'general', 'incident']
    
    def generate_training_labels(self, texts):
        """Generate training labels based on content analysis"""
        labels = []
        
        # Category keywords
        category_keywords = {
            'complaint': [
                'lambat', 'slow', 'teruk', 'bad', 'kenapa', 'why', 'complain',
                'disappointed', 'frustrated', 'angry', 'useless', 'inefficient',
                'tak response', 'no response', 'attitude kurang baik', 'poor service'
            ],
            'compliment': [
                'terima kasih', 'thank you', 'bagus', 'good', 'excellent', 'helpful',
                'professional', 'appreciate', 'well done', 'great job', 'keep up',
                'outstanding', 'brilliant', 'fantastic'
            ],
            'incident': [
                'breaking', 'emergency', 'arrest', 'caught', 'bust', 'operation',
                'accident', 'robbery', 'crime', 'investigation', 'suspect',
                'urgent', 'alert', 'major', 'serious'
            ],
            'general': [
                'patrol', 'roadblock', 'ops', 'announcement', 'nampak', 'saw',
                'ongoing', 'traffic', 'check', 'reminder', 'info', 'update'
            ]
        }
        
        for text in texts:
            text_lower = str(text).lower()
            category_scores = {}
            
            for category, keywords in category_keywords.items():
                score = sum(1 for keyword in keywords if keyword in text_lower)
                category_scores[category] = score
            
            # Assign category with highest score
            best_category = max(category_scores, key=category_scores.get)
            
            # If no clear winner, use additional rules
            if category_scores[best_category] == 0:
                if any(word in text_lower for word in ['?', 'kenapa', 'why']):
                    best_category = 'complaint'
                elif any(word in text_lower for word in ['terima', 'thank']):
                    best_category = 'compliment'
                elif any(word in text_lower for word in ['breaking', 'emergency']):
                    best_category = 'incident'
                else:
                    best_category = 'general'
            
            labels.append(best_category)
        
        return labels
    
    def train(self, texts):
        """Train the content classification model"""
        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        
        # Generate labels
        labels = self.generate_training_labels(texts)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, labels, test_size=0.2, random_state=42, stratify=labels
        )
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        accuracy = np.mean(y_pred == y_test)
        
        self.is_trained = True
        
        # Store training metrics
        self.training_accuracy = accuracy
        self.training_report = classification_report(
            y_test, y_pred, 
            target_names=self.categories,
            output_dict=True
        )
        
        return accuracy
    
    def predict(self, texts):
        """Predict content category for texts"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        predictions = self.model.predict(processed_texts)
        
        return predictions.tolist()
    
    def predict_proba(self, texts):
        """Get prediction probabilities for content categories"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        probabilities = self.model.predict_proba(processed_texts)
        
        return probabilities

class MLModelManager:
    def __init__(self):
        self.sentiment_analyzer = SentimentAnalyzer()
        self.content_classifier = ContentClassifier()
    
    def train_all_models(self, texts):
        """Train both sentiment and content classification models"""
        st.write("🔄 Training sentiment analysis model...")
        sentiment_accuracy = self.sentiment_analyzer.train(texts)
        
        st.write("🔄 Training content classification model...")
        content_accuracy = self.content_classifier.train(texts)
        
        return {
            'sentiment_accuracy': sentiment_accuracy,
            'content_accuracy': content_accuracy
        }
    
    def get_model_metrics(self):
        """Get performance metrics for both models"""
        metrics = {}
        
        if self.sentiment_analyzer.is_trained:
            metrics['sentiment'] = {
                'accuracy': self.sentiment_analyzer.training_accuracy,
                'report': self.sentiment_analyzer.training_report
            }
        
        if self.content_classifier.is_trained:
            metrics['content'] = {
                'accuracy': self.content_classifier.training_accuracy,
                'report': self.content_classifier.training_report
            }
        
        return metrics
