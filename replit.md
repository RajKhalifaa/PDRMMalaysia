# PDRM Social Media Analytics Dashboard

## Overview

The PDRM Social Media Analytics Dashboard is a comprehensive Streamlit-based web application designed for the Royal Malaysia Police (Polis DiRaja Malaysia) to monitor and analyze social media mentions, sentiment, and public engagement across multiple platforms. The system provides real-time analytics of social media content related to PDRM operations, public complaints, compliments, and general mentions across Instagram, X (Twitter), TikTok, and Facebook.

The dashboard features automated data generation with realistic Malaysian-context content, machine learning-powered sentiment analysis and content classification, interactive visualizations using Plotly, and professional government-styled UI components. It serves as a strategic tool for law enforcement agencies to understand public perception, identify trending issues, and improve community relations through data-driven insights.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

**Frontend Architecture**: Built using Streamlit as the primary web framework, providing a responsive single-page application with real-time data updates. The UI implements a professional government styling with custom CSS, featuring a blue color scheme (#1f4e79, #2d5aa0) consistent with official government branding. The dashboard uses a modular component-based architecture where `dashboard_components.py` handles all visualization logic, separating concerns between data processing and presentation.

**Data Layer**: The system uses an in-memory data approach with synthetic data generation through the `SocialMediaDataGenerator` class. This generator creates realistic social media posts with Malaysian context, including local locations, Malay and English text mixing, PDRM-specific keywords, and categorized content types (complaints, compliments, incidents, general mentions). Data is structured as pandas DataFrames with comprehensive metadata including sentiment scores, engagement metrics, user demographics, and geographic information.

**Machine Learning Pipeline**: Implements a dual-model approach using scikit-learn for text analysis. The `SentimentAnalyzer` uses TfidfVectorizer with MultinomialNB for sentiment classification (positive, negative, neutral), while the `ContentClassifier` employs SVC for categorizing posts into complaint, compliment, incident, and general types. Both models include custom text preprocessing for bilingual (English/Malay) content with stopword removal, stemming, and social media-specific cleaning.

**Visualization Layer**: Utilizes Plotly Express and Plotly Graph Objects for interactive charts and visualizations. The system provides real-time metrics dashboards, sentiment analysis over time, platform-wise engagement comparisons, geographic distribution maps, and trend analysis charts. All visualizations follow a consistent color scheme and responsive design principles.

**State Management**: Leverages Streamlit's session state for maintaining user interactions, filter selections, and generated data across page reloads. The application implements caching strategies for ML model predictions and expensive data operations to ensure responsive performance.

## External Dependencies

**Core Framework**: Streamlit serves as the primary web application framework, providing the foundation for the dashboard interface and interactive components.

**Data Processing**: pandas and numpy handle all data manipulation, filtering, and statistical calculations. The system relies heavily on pandas DataFrames for structured data management and analysis operations.

**Visualization**: Plotly (plotly.express and plotly.graph_objects) powers all interactive charts, graphs, and visual analytics components. This provides professional-grade visualizations with hover interactions, zoom capabilities, and responsive design.

**Machine Learning**: scikit-learn provides the ML infrastructure including TfidfVectorizer for text feature extraction, MultinomialNB for sentiment analysis, and SVC for content classification. NLTK handles natural language processing tasks including tokenization, stemming, and stopword removal for both English and Malay languages.

**Synthetic Data Generation**: Faker library with Malaysian locale (ms_MY) generates realistic usernames, locations, and demographic data. The system uses numpy's random functions for statistical data generation following realistic social media patterns.

**Utility Libraries**: datetime and timedelta handle all timestamp operations and date filtering. re (regex) processes text cleaning and pattern matching for social media content preprocessing.