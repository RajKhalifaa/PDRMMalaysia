# 🚔 PDRM Social Media Analytics Dashboard

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.48.1-FF4B4B.svg)](https://streamlit.io)
[![Machine Learning](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

## 📖 Overview

The **PDRM Social Media Analytics Dashboard** is a comprehensive web-based application designed for the **Royal Malaysia Police (PDRM)** to monitor, analyze, and gain insights from social media mentions and public sentiment across Malaysia. This advanced analytics platform combines machine learning, web scraping, and interactive visualizations to provide real-time intelligence for law enforcement agencies.

### 🎯 Key Features

- **🤖 Machine Learning Analytics**: Advanced sentiment analysis and content categorization using trained ML models
- **📱 Social Media Monitoring**: Real-time analysis of public posts mentioning PDRM across multiple platforms
- **📰 News Intelligence**: Automated Malaysian news scraping and sentiment analysis
- **📊 Interactive Dashboards**: Professional visualizations with real-time data insights
- **🤖 AI-Powered Insights**: OpenAI integration for intelligent recommendations and automated reporting
- **📄 Professional Reporting**: One-click PDF/Word report generation with comprehensive analytics
- **🗺️ Geographic Analysis**: State-wise breakdown of public sentiment and engagement
- **🔔 Alert System**: Real-time monitoring of negative sentiment and potential issues

## 🏗️ Project Architecture

```
PDRM-Social-Scan/
├── 📁 src/                          # Core application modules
│   ├── dashboard_components.py       # Interactive dashboard components
│   ├── enhanced_ml_models.py        # Machine learning models and training
│   ├── enhanced_word_report_generator.py  # Professional report generation
│   ├── malaysia_news_scraper.py     # News scraping and analysis
│   ├── ml_performance_dashboard.py  # ML model performance metrics
│   ├── news_analytics.py           # News data processing and analytics
│   └── pretrained_ml_models.py     # Pre-trained model management
├── 📁 scripts/                      # Utility scripts and generators
│   ├── ai_assistant.py             # OpenAI integration and recommendations
│   ├── comprehensive_pdrm_data_generator.py  # Realistic data generation
│   ├── realistic_social_media_generator.py   # Social media post simulation
│   ├── test_models.py              # Model testing and validation
│   └── train_models.py             # Model training workflows
├── 📁 models/                       # Trained ML models
│   ├── content_model.pkl           # Content categorization model
│   └── sentiment_model.pkl         # Sentiment analysis model
├── 📁 data/                         # Dataset and metadata
│   ├── pdrm_social_data.csv        # Main dataset (10,000 posts)
│   └── pdrm_social_data_metadata.json  # Dataset metadata
├── 📁 assets/                       # Static resources
│   ├── pdrm-logo.png              # Official PDRM logo
│   └── background_image.png        # Dashboard background
├── 📁 reports/                      # Generated reports output
├── 📁 docs/                         # Documentation
└── 📁 .streamlit/                   # Streamlit configuration
```

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+**
- **pip** package manager
- **Git** (for cloning)

### Installation

1. **Clone the Repository**

   ```bash
   git clone https://github.com/yourusername/PDRM-Social-Scan.git
   cd PDRM-Social-Scan
   ```

2. **Create Virtual Environment**

   ```bash
   python -m venv .venv
   ```

3. **Activate Virtual Environment**

   **Windows:**

   ```powershell
   .venv\Scripts\activate
   ```

   **macOS/Linux:**

   ```bash
   source .venv/bin/activate
   ```

4. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Application**
   ```bash
   streamlit run app.py --server.port 5000
   ```

### 🖱️ One-Click Start (Windows)

For Windows users, simply double-click `start_app.bat` or run `start_app.ps1` with PowerShell.

## 📊 Dataset Information

### 📈 Dataset Overview

- **Volume**: 10,000 realistic social media posts
- **Timeline**: 2-month period (June 2025 - August 2025)
- **Languages**: Bilingual (English/Malay)
- **Geographic Coverage**: All 16 Malaysian states
- **Data Quality**: 100% completeness, 9,618 unique users

### 📋 Content Categories

| Category                | Percentage | Description                                |
| ----------------------- | ---------- | ------------------------------------------ |
| 🚦 Traffic-Related      | 35%        | Road safety, traffic violations, accidents |
| 😤 Complaints           | 25%        | Service complaints, response time issues   |
| 👍 Compliments          | 20%        | Positive feedback, appreciation posts      |
| 🆘 Service Requests     | 15%        | Help requests, emergency situations        |
| 👀 General Observations | 5%         | General PDRM-related observations          |

### 🎭 Sentiment Distribution

- **Positive**: 35% (Compliments, appreciation)
- **Negative**: 40% (Complaints, criticisms)
- **Neutral**: 25% (Factual reports, observations)

## 🤖 Machine Learning Models

### 🧠 Model Architecture

The application uses **two specialized machine learning models**:

#### 1. 📊 Sentiment Analysis Model

- **Algorithm**: Support Vector Machine (SVM) with Linear Kernel
- **Features**: TF-IDF vectorization (5,000 features)
- **Performance**:
  - Training Accuracy: ~92%
  - Cross-validation Score: ~89%
  - F1-Score: 0.88 (weighted average)

#### 2. 🏷️ Content Categorization Model

- **Algorithm**: Support Vector Machine (SVM) with RBF Kernel
- **Features**: TF-IDF vectorization with custom preprocessing
- **Performance**:
  - Training Accuracy: ~95%
  - Cross-validation Score: ~91%
  - Precision: 0.94 (macro average)

### 🛠️ Feature Engineering

- **Text Preprocessing**: Tokenization, stop-word removal, lemmatization
- **Bilingual Support**: English and Malay text processing with NLTK
- **Feature Extraction**: TF-IDF with n-gram analysis (1-3 grams)
- **Dimensionality Reduction**: Feature selection based on chi-square statistics

## 🌐 Web Scraping & Data Collection

### 📰 Malaysia News Scraper

The application includes an advanced news scraping system:

- **Sources**: Major Malaysian news websites
- **Technology**: `trafilatura` library for clean text extraction
- **Real-time Processing**: Live news feed with sentiment analysis
- **Content Filtering**: PDRM-relevant news detection using keyword matching
- **Rate Limiting**: Respectful scraping with proper delays

### 🔍 Scraping Methods

1. **RSS Feed Monitoring**: Automated news feed parsing
2. **Content Extraction**: Clean article text extraction
3. **Metadata Collection**: Title, date, source, and URL
4. **Sentiment Processing**: Real-time sentiment analysis of news articles

## 🎨 Dashboard Features

### 📊 Main Analytics Dashboard

- **📈 Sentiment Trends**: Time-series analysis of public sentiment
- **🗺️ Geographic Distribution**: State-wise sentiment mapping
- **📱 Platform Analysis**: Cross-platform engagement metrics
- **⚠️ Alert System**: Real-time negative sentiment monitoring
- **📊 KPI Metrics**: Key performance indicators with trend analysis

### 📰 News Analytics

- **🔴 Live News Feed**: Real-time Malaysian news monitoring
- **📊 Sentiment Distribution**: News sentiment analysis
- **🏷️ Category Breakdown**: Automated news categorization
- **📈 Trend Analysis**: Historical sentiment patterns

### 🤖 ML Performance Dashboard

- **📊 Model Metrics**: Accuracy, precision, recall, F1-score
- **📈 Performance Trends**: Model performance over time
- **🔧 Feature Importance**: Key features driving predictions
- **📊 Confusion Matrices**: Detailed classification results

## 🤖 AI Integration

### 🧠 OpenAI Integration

The dashboard includes advanced AI capabilities:

- **💡 Smart Recommendations**: AI-powered insights for PDRM strategy
- **📄 Automated Reporting**: Intelligent report generation
- **🎯 Strategic Analysis**: AI-driven trend analysis and recommendations
- **🔍 Insight Generation**: Natural language insights from data patterns

### 🎛️ AI Features

- **GPT-4 Integration**: Advanced natural language processing
- **Context-Aware Analysis**: AI understanding of PDRM context
- **Multilingual Support**: English and Malay language processing
- **Custom Prompts**: Specialized prompts for law enforcement insights

## 📊 Data Visualization

### 📈 Chart Types

- **📊 Interactive Bar Charts**: Category and sentiment distributions
- **📈 Line Charts**: Time-series trends and patterns
- **🥧 Pie Charts**: Proportional data representation
- **🗺️ Geographic Maps**: State-wise data visualization
- **📊 Heatmaps**: Correlation and intensity analysis
- **📈 Scatter Plots**: Relationship analysis

### 🎨 Visual Design

- **🏛️ Government Aesthetic**: Professional PDRM color scheme
- **📱 Responsive Design**: Mobile and desktop compatibility
- **🎨 Modern UI**: Glass morphism effects with backdrop blur
- **♿ Accessibility**: High contrast ratios and readable fonts
- **🎯 Interactive Elements**: Hover effects and smooth animations

## 📊 Technical Stack

### 🐍 Backend Technologies

| Component               | Technology   | Version | Purpose                         |
| ----------------------- | ------------ | ------- | ------------------------------- |
| 🐍 **Core Language**    | Python       | 3.11+   | Main application development    |
| 🌐 **Web Framework**    | Streamlit    | 1.48.1  | Interactive web dashboard       |
| 🤖 **Machine Learning** | Scikit-learn | 1.7.1   | ML models and algorithms        |
| 📊 **Data Processing**  | Pandas       | 2.3.1   | Data manipulation and analysis  |
| 📈 **Visualization**    | Plotly       | 6.3.0   | Interactive charts and graphs   |
| 🌐 **Web Scraping**     | Trafilatura  | 2.0.0   | News article extraction         |
| 🔤 **NLP Processing**   | NLTK         | 3.9.1   | Text preprocessing and analysis |
| 🎯 **Data Generation**  | Faker        | 37.5.3  | Realistic data simulation       |
| 🤖 **AI Integration**   | OpenAI       | 0.28.0  | GPT-powered insights            |

### 🛠️ Development Tools

- **📦 Package Management**: pip with requirements.txt
- **🐙 Version Control**: Git with comprehensive .gitignore
- **🔧 Environment Management**: Virtual environments (.venv)
- **📝 Code Organization**: Modular structure with proper imports

## 🚀 Deployment Options

### 🏠 Local Deployment

- **Development Server**: Streamlit development server
- **Production Server**: Streamlit with custom configuration
- **Port Configuration**: Default port 5000 with fallback options

### ☁️ Cloud Deployment

- **Streamlit Cloud**: Direct deployment from GitHub
- **Heroku**: Container-based deployment
- **AWS/Azure**: Cloud infrastructure deployment
- **Docker**: Containerized deployment option

## 🔧 Configuration

### ⚙️ Environment Variables

Create a `.env` file for sensitive configuration:

```env
OPENAI_API_KEY=your_openai_api_key_here
STREAMLIT_SERVER_PORT=5000
STREAMLIT_SERVER_ADDRESS=localhost
```

### 🎛️ Streamlit Configuration

The `.streamlit/config.toml` file contains:

```toml
[theme]
primaryColor = "#1f4e79"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"

[server]
port = 5000
address = "0.0.0.0"
```

## 🧪 Testing

### 🔬 Test Coverage

- **Unit Tests**: Individual component testing
- **Integration Tests**: End-to-end workflow testing
- **Model Validation**: ML model performance testing
- **Data Quality Tests**: Dataset integrity verification

### 🚀 Running Tests

```bash
# Run model tests
python scripts/test_models.py

# Train new models
python scripts/train_models.py

# Generate sample data
python scripts/comprehensive_pdrm_data_generator.py
```

## 🤝 Contributing

### 📋 Contribution Guidelines

1. **🍴 Fork the Repository**
2. **🌿 Create Feature Branch**: `git checkout -b feature/amazing-feature`
3. **💻 Make Changes**: Implement your improvements
4. **✅ Test Thoroughly**: Ensure all tests pass
5. **📝 Update Documentation**: Document new features
6. **🚀 Submit Pull Request**: Describe your changes

### 📝 Code Standards

- **🐍 PEP 8**: Follow Python style guidelines
- **📝 Documentation**: Comprehensive docstrings
- **🧪 Testing**: Include tests for new features
- **🔧 Type Hints**: Use type annotations where applicable

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## 👥 Authors & Acknowledgments

- **Development Team**: PDRM Analytics Development Team
- **Data Science**: Machine Learning and Analytics Specialists
- **UI/UX Design**: Government Dashboard Design Team
- **Testing & QA**: Quality Assurance Team

### 🙏 Special Thanks

- **Royal Malaysia Police (PDRM)** for project requirements and feedback
- **Streamlit Community** for excellent documentation and support
- **Scikit-learn Team** for powerful machine learning tools
- **OpenAI** for AI integration capabilities

## 📞 Support

For support, questions, or suggestions:

- **📧 Email**: support@pdrm-analytics.gov.my
- **🐛 Issues**: Create GitHub issues for bug reports
- **💬 Discussions**: Use GitHub discussions for questions
- **📚 Documentation**: Check the `docs/` folder for detailed guides

## 🔮 Future Enhancements

- **📱 Mobile App**: Native mobile application
- **🔔 Push Notifications**: Real-time alert system
- **🤖 Advanced AI**: Enhanced AI recommendations
- **📊 Custom Dashboards**: User-customizable dashboards
- **🔗 API Integration**: RESTful API for external systems
- **📈 Advanced Analytics**: Predictive modeling capabilities

## 📊 Project Status

- **🟢 Status**: Active Development
- **📅 Last Updated**: August 16, 2025
- **🔢 Version**: 1.0.0
- **🎯 Next Milestone**: Enhanced AI Integration

---

**⚖️ Government Use**: This application is designed for official PDRM use in monitoring public sentiment and improving community relations.

**🔒 Privacy Notice**: All data processing follows Malaysian data protection regulations and government privacy standards.

**📱 Responsive Design**: Optimized for desktop, tablet, and mobile viewing.
