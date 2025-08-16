# PDRM Social Media Analytics Dashboard - Project Cleanup

## Current Issues to Fix:

1. Duplicate files in root and src/ directories
2. Mixed organization of Python files
3. Inconsistent file placement
4. Legacy files that should be moved or removed

## Target Structure:

```
PDRMSocialScan/
├── app.py                          # Main application entry point
├── pyproject.toml                  # Project configuration
├── requirements.txt                # Python dependencies
├── README.md                       # Main documentation
├── LICENSE                         # License file
├── .gitignore                      # Git ignore rules
├── .env.example                    # Environment template
├── start_app.bat                   # Windows startup script
├── start_app.ps1                   # PowerShell startup script
├──
├── src/                           # Source code
│   ├── __init__.py
│   ├── dashboard_components.py     # UI components
│   ├── news_analytics.py          # News analysis module
│   ├── enhanced_ml_models.py      # ML models
│   ├── pretrained_ml_models.py    # Model persistence
│   ├── malaysia_news_scraper.py   # Web scraping
│   └── enhanced_word_report_generator.py # Report generation
│
├── scripts/                       # Utility scripts
│   ├── __init__.py
│   ├── train_models.py            # Model training
│   └── realistic_social_media_generator.py
│
├── data/                          # Data files
│   ├── pdrm_social_data.csv
│   └── pdrm_social_data_metadata.json
│
├── models/                        # Trained ML models
│   ├── sentiment_model.pkl
│   └── content_model.pkl
│
├── docs/                          # Documentation
│   ├── SETUP_INSTRUCTIONS.txt
│   ├── FEATURE_STATUS_REPORT.md
│   ├── CHANGELOG.md
│   └── CONTRIBUTING.md
│
├── assets/                        # Static assets
│   └── pdrm_logo.png
│
└── reports/                       # Generated reports
```

## Cleanup Actions:

1. Move duplicate files to correct locations
2. Remove redundant files
3. Update import paths if needed
4. Create missing **init**.py files
5. Clean up root directory
