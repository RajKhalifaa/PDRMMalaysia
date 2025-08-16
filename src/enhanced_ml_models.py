#!/usr/bin/env python3
"""
Enhanced ML Models for PDRM Social Media Analytics
Includes comprehensive model comparison and performance visualization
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
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    accuracy_score,
    precision_recall_fscore_support,
)
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import re
import streamlit as st
from datetime import datetime
from typing import Dict, List, Tuple
import json


class EnhancedTextPreprocessor:
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find("tokenizers/punkt")
        except LookupError:
            nltk.download("punkt")

        try:
            nltk.data.find("tokenizers/punkt_tab")
        except LookupError:
            nltk.download("punkt_tab")

        try:
            nltk.data.find("corpora/stopwords")
        except LookupError:
            nltk.download("stopwords")

        # Initialize stemmer and stopwords
        self.stemmer = PorterStemmer()

        # Enhanced multilingual stopwords (English + Malay)
        english_stops = set(stopwords.words("english"))
        malay_stops = {
            "yang",
            "dan",
            "di",
            "ke",
            "dari",
            "untuk",
            "dengan",
            "pada",
            "dalam",
            "ini",
            "itu",
            "adalah",
            "akan",
            "atau",
            "juga",
            "tidak",
            "ada",
            "sudah",
            "belum",
            "bisa",
            "dapat",
            "harus",
            "karena",
            "sangat",
            "saja",
            "jadi",
            "kalau",
            "kalo",
            "udah",
            "gak",
            "ga",
            "lah",
            "kan",
            "jer",
            "la",
            "pun",
            "kah",
            "tah",
            "nya",
            "an",
        }
        self.stopwords = english_stops.union(malay_stops)

        # PDRM-specific terms to preserve (not to be stemmed or removed)
        self.preserve_terms = {
            "pdrm",
            "police",
            "polis",
            "roadblock",
            "patrol",
            "arrest",
            "investigation",
            "crime",
            "traffic",
            "emergency",
            "ops",
        }

    def clean_text(self, text):
        """Enhanced text cleaning for Malaysian social media content"""
        if pd.isna(text):
            return ""

        text = str(text).lower()

        # Remove URLs
        text = re.sub(r"http\S+|www\S+|https\S+", "", text, flags=re.MULTILINE)

        # Handle mentions and hashtags (remove symbols but keep text)
        text = re.sub(r"[@#]", "", text)

        # Handle Malaysian slang contractions
        text = re.sub(r"won't", "will not", text)
        text = re.sub(r"can't", "cannot", text)
        text = re.sub(r"n't", " not", text)

        # Remove special characters but preserve PDRM terms
        # First mark PDRM terms
        preserved = []
        for term in self.preserve_terms:
            if term in text:
                preserved.append(term)

        # Remove special characters and numbers, keep only letters and spaces
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Restore preserved terms
        for term in preserved:
            if term not in text:  # Only restore if removed
                text = text + " " + term

        # Remove extra whitespace
        text = " ".join(text.split())

        return text

    def tokenize_and_stem(self, text):
        """Enhanced tokenization with PDRM context awareness"""
        text = self.clean_text(text)

        # Tokenize
        tokens = word_tokenize(text)

        # Process tokens with PDRM awareness
        processed_tokens = []
        for token in tokens:
            if len(token) > 2 and token not in self.stopwords:
                if token in self.preserve_terms:
                    # Don't stem PDRM-specific terms
                    processed_tokens.append(token)
                else:
                    # Stem other terms
                    processed_tokens.append(self.stemmer.stem(token))

        return " ".join(processed_tokens)


class EnhancedSentimentAnalyzer:
    def __init__(self):
        self.preprocessor = EnhancedTextPreprocessor()

        # Three diverse models with optimized parameters
        self.models = {
            "naive_bayes": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=8000,
                            ngram_range=(1, 3),
                            min_df=2,
                            max_df=0.95,
                            sublinear_tf=True,
                        ),
                    ),
                    ("classifier", MultinomialNB(alpha=0.01)),
                ]
            ),
            "svm_linear": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=8000,
                            ngram_range=(1, 2),
                            min_df=2,
                            max_df=0.95,
                            sublinear_tf=True,
                        ),
                    ),
                    (
                        "classifier",
                        SVC(kernel="linear", probability=True, C=1.0, random_state=42),
                    ),
                ]
            ),
            "logistic_regression": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=10000,
                            ngram_range=(1, 2),
                            min_df=2,
                            max_df=0.90,
                            sublinear_tf=True,
                        ),
                    ),
                    (
                        "classifier",
                        LogisticRegression(random_state=42, max_iter=1000, C=2.0),
                    ),
                ]
            ),
        }

        self.best_model = None
        self.best_model_name = None
        self.model_performances = {}
        self.is_trained = False
        self.label_mapping = {"positive": 2, "neutral": 1, "negative": 0}
        self.reverse_mapping = {v: k for k, v in self.label_mapping.items()}
        self.training_metadata = {}

    def generate_enhanced_training_labels(self, texts):
        """Enhanced label generation with PDRM context"""
        labels = []

        # Enhanced PDRM-specific sentiment indicators
        positive_keywords = {
            "appreciation": ["terima kasih", "thank you", "appreciate", "grateful"],
            "performance": [
                "bagus",
                "good",
                "excellent",
                "professional",
                "helpful",
                "efficient",
            ],
            "praise": [
                "well done",
                "great job",
                "fantastic",
                "outstanding",
                "brilliant",
            ],
            "support": ["support", "proud", "respect", "salute", "keep up"],
            "success": ["successful", "effective", "working", "improving"],
        }

        negative_keywords = {
            "performance": [
                "lambat",
                "slow",
                "teruk",
                "bad",
                "awful",
                "useless",
                "inefficient",
            ],
            "attitude": [
                "attitude",
                "kurang baik",
                "poor service",
                "unprofessional",
                "rude",
            ],
            "system": [
                "broken",
                "failed",
                "corrupt",
                "unfair",
                "biased",
                "incompetent",
            ],
            "frustration": [
                "disappointed",
                "frustrated",
                "angry",
                "fed up",
                "disgusted",
            ],
            "criticism": ["worst", "pathetic", "disgrace", "shame", "hopeless"],
        }

        neutral_keywords = {
            "observation": ["saw", "noticed", "spotted", "observed", "nampak"],
            "information": ["info", "update", "announcement", "alert", "reminder"],
            "activity": ["patrol", "roadblock", "ops", "operation", "check"],
            "reporting": ["report", "ongoing", "investigating", "monitoring"],
        }

        for text in texts:
            text_lower = str(text).lower()

            # Calculate weighted scores
            pos_score = 0
            neg_score = 0
            neu_score = 0

            # Positive scoring
            for category, keywords in positive_keywords.items():
                weight = 2 if category in ["appreciation", "praise"] else 1
                for keyword in keywords:
                    if keyword in text_lower:
                        pos_score += weight

            # Negative scoring
            for category, keywords in negative_keywords.items():
                weight = 2 if category in ["performance", "frustration"] else 1
                for keyword in keywords:
                    if keyword in text_lower:
                        neg_score += weight

            # Neutral scoring
            for category, keywords in neutral_keywords.items():
                for keyword in keywords:
                    if keyword in text_lower:
                        neu_score += 1

            # Decision logic with context awareness
            if neg_score > pos_score and neg_score > neu_score:
                labels.append("negative")
            elif pos_score > neg_score and pos_score > neu_score:
                labels.append("positive")
            elif neu_score > 0:
                labels.append("neutral")
            else:
                # PDRM-specific context rules
                if any(
                    word in text_lower
                    for word in ["emergency", "arrest", "crime", "accident"]
                ):
                    labels.append("neutral")  # Incident reports are typically neutral
                elif len(text_lower.split()) < 4:  # Very short posts
                    labels.append("neutral")
                else:
                    # Realistic distribution for PDRM social media
                    labels.append(
                        np.random.choice(
                            ["positive", "negative", "neutral"],
                            p=[
                                0.25,
                                0.40,
                                0.35,
                            ],  # Slightly more negative (complaints common)
                        )
                    )

        return labels

    def train_with_comprehensive_evaluation(self, texts):
        """Enhanced training with comprehensive model evaluation"""
        print("🚀 Starting comprehensive sentiment analysis training...")

        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]

        # Generate enhanced labels
        labels = self.generate_enhanced_training_labels(texts)

        # Convert to numerical
        y = [self.label_mapping[label] for label in labels]

        # Stratified split
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, y, test_size=0.25, random_state=42, stratify=y
        )

        best_f1_score = 0
        best_model_name = None

        # Comprehensive model evaluation
        for model_name, model in self.models.items():
            print(f"   🔄 Training and evaluating {model_name}...")

            try:
                # Train model
                model.fit(X_train, y_train)

                # Test set evaluation
                y_pred = model.predict(X_test)
                test_accuracy = accuracy_score(y_test, y_pred)

                # Cross-validation with stratified folds
                skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
                cv_scores = cross_val_score(
                    model, X_train, y_train, cv=skf, scoring="accuracy"
                )
                cv_mean = cv_scores.mean()
                cv_std = cv_scores.std()

                # Detailed metrics
                precision, recall, f1, _ = precision_recall_fscore_support(
                    y_test, y_pred, average="weighted", zero_division=0
                )

                # Classification report
                class_report = classification_report(
                    y_test,
                    y_pred,
                    target_names=["negative", "neutral", "positive"],
                    output_dict=True,
                    zero_division=0,
                )

                # Store comprehensive performance
                self.model_performances[model_name] = {
                    "test_accuracy": test_accuracy,
                    "cv_accuracy_mean": cv_mean,
                    "cv_accuracy_std": cv_std,
                    "precision": precision,
                    "recall": recall,
                    "f1_score": f1,
                    "classification_report": class_report,
                    "training_time": datetime.now().isoformat(),
                    "model_type": "sentiment_analysis",
                }

                print(
                    f"     ✓ Accuracy: {test_accuracy:.3f}, CV: {cv_mean:.3f} (±{cv_std:.3f}), F1: {f1:.3f}"
                )

                # Update best model based on F1 score (more balanced metric)
                if f1 > best_f1_score:
                    best_f1_score = f1
                    best_model_name = model_name
                    self.best_model = model

            except Exception as e:
                print(f"     ❌ Error training {model_name}: {str(e)}")
                continue

        if best_model_name:
            self.best_model_name = best_model_name
            self.is_trained = True

            # Store training metadata
            self.training_metadata = {
                "trained_at": datetime.now().isoformat(),
                "dataset_size": len(texts),
                "best_model": best_model_name,
                "best_f1_score": best_f1_score,
                "label_distribution": dict(pd.Series(labels).value_counts()),
                "preprocessing_stats": {
                    "avg_text_length": np.mean([len(text) for text in texts]),
                    "avg_processed_length": np.mean(
                        [len(pt.split()) for pt in processed_texts]
                    ),
                },
            }

            print(
                f"   ✅ Best sentiment model: {best_model_name} (F1: {best_f1_score:.3f})"
            )
            return self.model_performances
        else:
            raise Exception("No models were successfully trained")

    def predict(self, texts):
        """Predict sentiment with best model"""
        if not self.is_trained or self.best_model is None:
            raise ValueError("Model must be trained before prediction")

        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        predictions = self.best_model.predict(processed_texts)

        return [self.reverse_mapping[pred] for pred in predictions]

    def get_model_comparison_data(self):
        """Get formatted data for model comparison visualization"""
        if not self.model_performances:
            return None

        comparison_data = []
        for model_name, performance in self.model_performances.items():
            comparison_data.append(
                {
                    "Model": model_name.replace("_", " ").title(),
                    "Test Accuracy": performance["test_accuracy"],
                    "CV Accuracy": performance["cv_accuracy_mean"],
                    "CV Std": performance["cv_accuracy_std"],
                    "Precision": performance["precision"],
                    "Recall": performance["recall"],
                    "F1 Score": performance["f1_score"],
                    "Best Model": model_name == self.best_model_name,
                }
            )

        return pd.DataFrame(comparison_data)


class EnhancedContentClassifier:
    def __init__(self):
        self.preprocessor = EnhancedTextPreprocessor()

        # Three optimized models for content classification
        self.models = {
            "svm_rbf": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=6000,
                            ngram_range=(1, 2),
                            min_df=2,
                            max_df=0.90,
                            sublinear_tf=True,
                        ),
                    ),
                    (
                        "classifier",
                        SVC(
                            kernel="rbf",
                            probability=True,
                            C=1.5,
                            gamma="scale",
                            random_state=42,
                        ),
                    ),
                ]
            ),
            "random_forest": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=6000, ngram_range=(1, 3), min_df=2, max_df=0.85
                        ),
                    ),
                    (
                        "classifier",
                        RandomForestClassifier(
                            n_estimators=200,
                            random_state=42,
                            max_depth=25,
                            min_samples_split=5,
                            min_samples_leaf=2,
                        ),
                    ),
                ]
            ),
            "naive_bayes": Pipeline(
                [
                    (
                        "tfidf",
                        TfidfVectorizer(
                            max_features=6000, ngram_range=(1, 2), min_df=2, max_df=0.90
                        ),
                    ),
                    ("classifier", MultinomialNB(alpha=0.01)),
                ]
            ),
        }

        self.best_model = None
        self.best_model_name = None
        self.model_performances = {}
        self.is_trained = False
        self.categories = [
            "complaint",
            "compliment",
            "traffic_related",
            "service_request",
            "general_observation",
        ]
        self.training_metadata = {}

    def generate_enhanced_training_labels(self, texts):
        """Enhanced PDRM-specific content classification"""
        labels = []

        # Enhanced category keywords with weights
        category_indicators = {
            "complaint": {
                "service_issues": [
                    "lambat",
                    "slow",
                    "tak response",
                    "no response",
                    "waiting",
                    "delay",
                ],
                "quality_issues": [
                    "teruk",
                    "bad",
                    "poor",
                    "kurang baik",
                    "attitude",
                    "rude",
                    "unprofessional",
                ],
                "system_problems": [
                    "crowded",
                    "unfair",
                    "broken",
                    "tidak adil",
                    "problem",
                ],
                "dissatisfaction": [
                    "disappointed",
                    "frustrated",
                    "angry",
                    "complain",
                    "fed up",
                ],
            },
            "compliment": {
                "appreciation": ["terima kasih", "thank you", "appreciate", "grateful"],
                "praise": [
                    "bagus",
                    "good",
                    "excellent",
                    "professional",
                    "helpful",
                    "friendly",
                ],
                "recognition": [
                    "well done",
                    "great job",
                    "outstanding",
                    "brilliant",
                    "respect",
                ],
                "support": ["keep up", "proud", "salute", "support", "good work"],
            },
            "traffic_related": {
                "traffic_enforcement": [
                    "roadblock",
                    "speed trap",
                    "traffic police",
                    "summons",
                    "fine",
                ],
                "traffic_management": [
                    "jam",
                    "congestion",
                    "traffic light",
                    "junction",
                    "flow",
                ],
                "traffic_incidents": ["accident", "breakdown", "collision", "crash"],
                "parking_issues": [
                    "parking",
                    "double park",
                    "illegal parking",
                    "tow",
                    "clamp",
                ],
            },
            "service_request": {
                "help_needed": [
                    "need help",
                    "can pdrm",
                    "request",
                    "please help",
                    "tolong",
                ],
                "reporting": [
                    "want to report",
                    "need report",
                    "how to report",
                    "missing",
                    "lost",
                ],
                "security_concerns": [
                    "not safe",
                    "suspicious",
                    "dangerous",
                    "crime area",
                ],
                "assistance": [
                    "assistance",
                    "support needed",
                    "emergency",
                    "urgent help",
                ],
            },
            "general_observation": {
                "routine_activity": [
                    "patrol",
                    "saw pdrm",
                    "spotted",
                    "noticed",
                    "presence",
                ],
                "information": ["info", "update", "announcement", "notice"],
                "community_engagement": [
                    "visit",
                    "program",
                    "campaign",
                    "meeting",
                    "talk",
                ],
                "casual_mention": ["pdrm", "police", "station", "officer", "car"],
            },
        }

        for text in texts:
            text_lower = str(text).lower()
            category_scores = {}

            # Calculate weighted scores for each category
            for category, subcategories in category_indicators.items():
                total_score = 0
                for subcat, keywords in subcategories.items():
                    # Weight certain subcategories higher
                    weight = (
                        2
                        if subcat
                        in [
                            "help_needed",
                            "appreciation",
                            "service_issues",
                            "traffic_enforcement",
                        ]
                        else 1
                    )
                    for keyword in keywords:
                        if keyword in text_lower:
                            total_score += weight
                category_scores[category] = total_score

            # Assign category with highest score
            if all(score == 0 for score in category_scores.values()):
                # Context-based fallback assignment
                if (
                    "?" in text
                    or "why" in text_lower
                    or "kenapa" in text_lower
                    or "can pdrm" in text_lower
                ):
                    if "help" in text_lower or "tolong" in text_lower:
                        best_category = "service_request"
                    else:
                        best_category = "complaint"
                elif any(
                    word in text_lower
                    for word in ["traffic", "jam", "roadblock", "accident"]
                ):
                    best_category = "traffic_related"
                elif any(
                    word in text_lower
                    for word in ["pdrm", "police", "patrol", "officer"]
                ):
                    best_category = "general_observation"
                else:
                    best_category = "general_observation"
            else:
                best_category = max(category_scores, key=category_scores.get)

            labels.append(best_category)

        return labels

    def train_with_comprehensive_evaluation(self, texts):
        """Enhanced training with comprehensive evaluation"""
        print("🚀 Starting comprehensive content classification training...")

        # Preprocess texts
        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]

        # Generate labels
        labels = self.generate_enhanced_training_labels(texts)

        # Stratified split
        X_train, X_test, y_train, y_test = train_test_split(
            processed_texts, labels, test_size=0.25, random_state=42, stratify=labels
        )

        best_f1_score = 0
        best_model_name = None

        # Train and evaluate each model
        for model_name, model in self.models.items():
            print(f"   🔄 Training and evaluating {model_name}...")

            try:
                # Train model
                model.fit(X_train, y_train)

                # Test set evaluation
                y_pred = model.predict(X_test)
                test_accuracy = accuracy_score(y_test, y_pred)

                # Cross-validation with stratified folds
                skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
                cv_scores = cross_val_score(
                    model, X_train, y_train, cv=skf, scoring="accuracy"
                )
                cv_mean = cv_scores.mean()
                cv_std = cv_scores.std()

                # Detailed metrics
                precision, recall, f1, _ = precision_recall_fscore_support(
                    y_test, y_pred, average="weighted", zero_division=0
                )

                # Classification report
                class_report = classification_report(
                    y_test,
                    y_pred,
                    target_names=self.categories,
                    output_dict=True,
                    zero_division=0,
                )

                # Store performance
                self.model_performances[model_name] = {
                    "test_accuracy": test_accuracy,
                    "cv_accuracy_mean": cv_mean,
                    "cv_accuracy_std": cv_std,
                    "precision": precision,
                    "recall": recall,
                    "f1_score": f1,
                    "classification_report": class_report,
                    "training_time": datetime.now().isoformat(),
                    "model_type": "content_classification",
                }

                print(
                    f"     ✓ Accuracy: {test_accuracy:.3f}, CV: {cv_mean:.3f} (±{cv_std:.3f}), F1: {f1:.3f}"
                )

                # Update best model
                if f1 > best_f1_score:
                    best_f1_score = f1
                    best_model_name = model_name
                    self.best_model = model

            except Exception as e:
                print(f"     ❌ Error training {model_name}: {str(e)}")
                continue

        if best_model_name:
            self.best_model_name = best_model_name
            self.is_trained = True

            # Store training metadata
            self.training_metadata = {
                "trained_at": datetime.now().isoformat(),
                "dataset_size": len(texts),
                "best_model": best_model_name,
                "best_f1_score": best_f1_score,
                "label_distribution": dict(pd.Series(labels).value_counts()),
                "categories": self.categories,
            }

            print(
                f"   ✅ Best content model: {best_model_name} (F1: {best_f1_score:.3f})"
            )
            return self.model_performances
        else:
            raise Exception("No models were successfully trained")

    def predict(self, texts):
        """Predict content category with best model"""
        if not self.is_trained or self.best_model is None:
            raise ValueError("Model must be trained before prediction")

        processed_texts = [self.preprocessor.tokenize_and_stem(text) for text in texts]
        predictions = self.best_model.predict(processed_texts)

        return predictions.tolist()

    def get_model_comparison_data(self):
        """Get formatted data for model comparison visualization"""
        if not self.model_performances:
            return None

        comparison_data = []
        for model_name, performance in self.model_performances.items():
            comparison_data.append(
                {
                    "Model": model_name.replace("_", " ").title(),
                    "Test Accuracy": performance["test_accuracy"],
                    "CV Accuracy": performance["cv_accuracy_mean"],
                    "CV Std": performance["cv_accuracy_std"],
                    "Precision": performance["precision"],
                    "Recall": performance["recall"],
                    "F1 Score": performance["f1_score"],
                    "Best Model": model_name == self.best_model_name,
                }
            )

        return pd.DataFrame(comparison_data)


class ComprehensiveMLManager:
    def __init__(self):
        self.sentiment_analyzer = EnhancedSentimentAnalyzer()
        self.content_classifier = EnhancedContentClassifier()
        self.training_completed = False
        self.training_summary = {}

    def train_all_models_comprehensive(self, texts):
        """Train both models with comprehensive evaluation"""
        print("🎯 Starting comprehensive ML model training pipeline...")
        start_time = datetime.now()

        try:
            # Train sentiment analysis models
            sentiment_performances = (
                self.sentiment_analyzer.train_with_comprehensive_evaluation(texts)
            )

            # Train content classification models
            content_performances = (
                self.content_classifier.train_with_comprehensive_evaluation(texts)
            )

            # Apply predictions to get realistic data
            print("🔮 Applying predictions to dataset...")
            predicted_sentiments = self.sentiment_analyzer.predict(texts)
            predicted_categories = self.content_classifier.predict(texts)

            # Create training summary
            end_time = datetime.now()
            self.training_summary = {
                "training_started": start_time.isoformat(),
                "training_completed": end_time.isoformat(),
                "training_duration_seconds": (end_time - start_time).total_seconds(),
                "dataset_size": len(texts),
                "sentiment_analysis": {
                    "best_model": self.sentiment_analyzer.best_model_name,
                    "best_f1": sentiment_performances[
                        self.sentiment_analyzer.best_model_name
                    ]["f1_score"],
                    "all_models": sentiment_performances,
                },
                "content_classification": {
                    "best_model": self.content_classifier.best_model_name,
                    "best_f1": content_performances[
                        self.content_classifier.best_model_name
                    ]["f1_score"],
                    "all_models": content_performances,
                },
                "predictions_applied": {
                    "sentiment_distribution": dict(
                        pd.Series(predicted_sentiments).value_counts()
                    ),
                    "category_distribution": dict(
                        pd.Series(predicted_categories).value_counts()
                    ),
                },
            }

            self.training_completed = True

            print(f"\n🎉 Comprehensive ML training completed successfully!")
            print(
                f"   Training time: {self.training_summary['training_duration_seconds']:.1f} seconds"
            )
            print(f"   Best sentiment model: {self.sentiment_analyzer.best_model_name}")
            print(f"   Best content model: {self.content_classifier.best_model_name}")

            return self.training_summary

        except Exception as e:
            print(f"❌ Error during comprehensive training: {str(e)}")
            raise

    def get_comprehensive_performance_data(self):
        """Get all performance data for visualization"""
        if not self.training_completed:
            return None

        return {
            "sentiment_comparison": self.sentiment_analyzer.get_model_comparison_data(),
            "content_comparison": self.content_classifier.get_model_comparison_data(),
            "training_summary": self.training_summary,
            "sentiment_metadata": self.sentiment_analyzer.training_metadata,
            "content_metadata": self.content_classifier.training_metadata,
        }

    def predict_all(self, texts):
        """Predict both sentiment and category for texts"""
        if not self.training_completed:
            raise ValueError("Models must be trained before prediction")

        sentiments = self.sentiment_analyzer.predict(texts)
        categories = self.content_classifier.predict(texts)

        return sentiments, categories

    def save_training_results(self, filename="ml_training_results.json"):
        """Save comprehensive training results"""
        if not self.training_completed:
            raise ValueError("No training results to save")

        results = {
            "comprehensive_ml_results": self.training_summary,
            "sentiment_analyzer": {
                "model_performances": self.sentiment_analyzer.model_performances,
                "training_metadata": self.sentiment_analyzer.training_metadata,
                "best_model": self.sentiment_analyzer.best_model_name,
            },
            "content_classifier": {
                "model_performances": self.content_classifier.model_performances,
                "training_metadata": self.content_classifier.training_metadata,
                "best_model": self.content_classifier.best_model_name,
            },
        }

        with open(filename, "w") as f:
            json.dump(results, f, indent=2)

        print(f"💾 Training results saved to {filename}")
        return filename
