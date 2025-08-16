#!/usr/bin/env python3
"""
ML Models Performance Dashboard Component
Comprehensive visualization of ML model performance comparisons
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
from typing import Dict, List

class MLPerformanceDashboard:
    def __init__(self):
        self.colors = {
            'primary': '#1f4e79',
            'secondary': '#2d5aa0',
            'success': '#28a745',
            'warning': '#ffc107',
            'danger': '#dc3545',
            'info': '#17a2b8',
            'light': '#f8f9fa',
            'dark': '#343a40'
        }
        
        self.model_colors = {
            'Naive Bayes': '#1f77b4',
            'Svm Linear': '#ff7f0e',
            'Logistic Regression': '#2ca02c',
            'Svm Rbf': '#d62728',
            'Random Forest': '#9467bd'
        }
    
    def render_performance_overview(self, performance_data: Dict):
        """Render comprehensive ML performance overview"""
        if not performance_data:
            st.error("⚠️ No ML performance data available. Please train the models first.")
            return
        
        training_summary = performance_data.get('training_summary', {})
        sentiment_comparison = performance_data.get('sentiment_comparison')
        content_comparison = performance_data.get('content_comparison')
        
        # Header section
        st.markdown("""
        <div style="
            background: linear-gradient(90deg, #1f4e79 0%, #2d5aa0 100%);
            padding: 1.5rem;
            border-radius: 10px;
            margin-bottom: 2rem;
            text-align: center;
            color: white;
        ">
            <h2 style="margin: 0; font-size: 1.8rem;">🤖 ML Models Performance Dashboard</h2>
            <p style="margin: 0.5rem 0 0 0; opacity: 0.9;">Comprehensive Analysis of Sentiment Analysis & Content Classification Models</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Training summary metrics
        if training_summary:
            self.render_training_summary(training_summary)
        
        # Model comparison sections
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 💬 Sentiment Analysis Models")
            if sentiment_comparison is not None and not sentiment_comparison.empty:
                self.render_model_comparison(sentiment_comparison, "sentiment")
            else:
                st.warning("No sentiment analysis data available")
        
        with col2:
            st.markdown("### 📊 Content Classification Models")
            if content_comparison is not None and not content_comparison.empty:
                self.render_model_comparison(content_comparison, "content")
            else:
                st.warning("No content classification data available")
        
        # Detailed performance metrics
        st.markdown("---")
        st.markdown("### 📊 Detailed Performance Metrics")
        
        # Performance comparison charts
        if sentiment_comparison is not None and content_comparison is not None:
            self.render_comprehensive_comparison_charts(sentiment_comparison, content_comparison)
        
        # Model insights and recommendations
        self.render_model_insights(performance_data)
    
    def render_training_summary(self, training_summary: Dict):
        """Render training summary metrics"""
        st.markdown("### 🎦 Training Summary")
        
        # Extract key metrics
        training_time = training_summary.get('training_duration_seconds', 0)
        dataset_size = training_summary.get('dataset_size', 0)
        sentiment_data = training_summary.get('sentiment_analysis', {})
        content_data = training_summary.get('content_classification', {})
        
        # Create metrics columns
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric(
                label="📊 Dataset Size",
                value=f"{dataset_size:,}",
                help="Total number of texts used for training"
            )
        
        with col2:
            st.metric(
                label="⏱️ Training Time",
                value=f"{training_time:.1f}s",
                help="Total time taken for comprehensive model training"
            )
        
        with col3:
            sentiment_f1 = sentiment_data.get('best_f1', 0)
            st.metric(
                label="💬 Best Sentiment F1",
                value=f"{sentiment_f1:.3f}",
                help=f"Best F1 score from {sentiment_data.get('best_model', 'N/A')}"
            )
        
        with col4:
            content_f1 = content_data.get('best_f1', 0)
            st.metric(
                label="📊 Best Content F1",
                value=f"{content_f1:.3f}",
                help=f"Best F1 score from {content_data.get('best_model', 'N/A')}"
            )
        
        with col5:
            total_models = 0
            if sentiment_data.get('all_models'):
                total_models += len(sentiment_data['all_models'])
            if content_data.get('all_models'):
                total_models += len(content_data['all_models'])
            
            st.metric(
                label="🤖 Models Trained",
                value=str(total_models),
                help="Total number of models trained and evaluated"
            )
        
        # Best models info
        st.markdown("#### 🏆 Champion Models")
        col1, col2 = st.columns(2)
        
        with col1:
            st.success(f"💬 **Sentiment Analysis Champion:** {sentiment_data.get('best_model', 'N/A').replace('_', ' ').title()}")
        
        with col2:
            st.success(f"📊 **Content Classification Champion:** {content_data.get('best_model', 'N/A').replace('_', ' ').title()}")
    
    def render_model_comparison(self, comparison_df: pd.DataFrame, model_type: str):
        """Render model comparison table and chart"""
        if comparison_df.empty:
            st.warning(f"No {model_type} comparison data available")
            return
        
        # Format the dataframe for display
        display_df = comparison_df.copy()
        
        # Format numerical columns
        numerical_columns = ['Test Accuracy', 'CV Accuracy', 'CV Std', 'Precision', 'Recall', 'F1 Score']
        for col in numerical_columns:
            if col in display_df.columns:
                if col == 'CV Std':
                    display_df[col] = display_df[col].apply(lambda x: f"±{x:.3f}")
                else:
                    display_df[col] = display_df[col].apply(lambda x: f"{x:.3f}")
        
        # Highlight best model
        def highlight_best(row):
            if 'Best Model' in row and row['Best Model']:
                return ['background-color: #d4edda; font-weight: bold'] * len(row)
            else:
                return [''] * len(row)
        
        # Display comparison table
        columns_to_show = [col for col in display_df.columns if col != 'Best Model']
        display_df_show = display_df[columns_to_show] if len(columns_to_show) > 0 else display_df
        
        if 'Best Model' in display_df.columns:
            st.dataframe(
                display_df_show.style.apply(highlight_best, axis=1),
                use_container_width=True
            )
        else:
            st.dataframe(display_df_show, use_container_width=True)
        
        # Create performance bar chart
        fig = go.Figure()
        
        metrics = ['Test Accuracy', 'CV Accuracy', 'Precision', 'Recall', 'F1 Score']
        x_pos = np.arange(len(comparison_df))
        
        for i, metric in enumerate(metrics):
            if metric in comparison_df.columns:
                fig.add_trace(go.Bar(
                    name=metric,
                    x=comparison_df['Model'],
                    y=comparison_df[metric],
                    text=[f"{val:.3f}" for val in comparison_df[metric]],
                    textposition='auto',
                    opacity=0.8
                ))
        
        fig.update_layout(
            title=f"{model_type.title()} Models Performance Comparison",
            xaxis_title="Models",
            yaxis_title="Score",
            barmode='group',
            height=400,
            showlegend=True,
            font=dict(size=10)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def render_comprehensive_comparison_charts(self, sentiment_df: pd.DataFrame, content_df: pd.DataFrame):
        """Render comprehensive comparison charts"""
        
        # F1 Score comparison chart
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Sentiment Analysis F1 Scores', 'Content Classification F1 Scores'),
            specs=[[{"type": "bar"}, {"type": "bar"}]]
        )
        
        # Sentiment F1 scores
        fig.add_trace(
            go.Bar(
                name="Sentiment Models",
                x=sentiment_df['Model'],
                y=sentiment_df['F1 Score'],
                text=[f"{val:.3f}" for val in sentiment_df['F1 Score']],
                textposition='auto',
                marker_color=[self.colors['success'] if best else self.colors['primary'] 
                            for best in sentiment_df['Best Model']],
                showlegend=False
            ),
            row=1, col=1
        )
        
        # Content F1 scores
        fig.add_trace(
            go.Bar(
                name="Content Models",
                x=content_df['Model'],
                y=content_df['F1 Score'],
                text=[f"{val:.3f}" for val in content_df['F1 Score']],
                textposition='auto',
                marker_color=[self.colors['success'] if best else self.colors['secondary'] 
                            for best in content_df['Best Model']],
                showlegend=False
            ),
            row=1, col=2
        )
        
        fig.update_layout(
            title_text="Model Performance Comparison: F1 Scores",
            height=500,
            font=dict(size=11)
        )
        
        fig.update_yaxes(title_text="F1 Score", row=1, col=1)
        fig.update_yaxes(title_text="F1 Score", row=1, col=2)
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Radar chart for multi-metric comparison
        st.markdown("#### 🕷️ Multi-Metric Radar Comparison")
        
        # Get best models from each category
        best_sentiment = sentiment_df[sentiment_df['Best Model']].iloc[0] if any(sentiment_df['Best Model']) else sentiment_df.iloc[0]
        best_content = content_df[content_df['Best Model']].iloc[0] if any(content_df['Best Model']) else content_df.iloc[0]
        
        # Create radar chart
        categories = ['Test Accuracy', 'CV Accuracy', 'Precision', 'Recall', 'F1 Score']
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=[best_sentiment[cat] for cat in categories],
            theta=categories,
            fill='toself',
            name=f"Sentiment: {best_sentiment['Model']}",
            line_color=self.colors['primary']
        ))
        
        fig.add_trace(go.Scatterpolar(
            r=[best_content[cat] for cat in categories],
            theta=categories,
            fill='toself',
            name=f"Content: {best_content['Model']}",
            line_color=self.colors['secondary']
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )
            ),
            showlegend=True,
            title="Champion Models Multi-Metric Comparison",
            height=500
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def render_model_insights(self, performance_data: Dict):
        """Render model insights and recommendations"""
        st.markdown("### 💡 Model Insights & Recommendations")
        
        sentiment_comparison = performance_data.get('sentiment_comparison')
        content_comparison = performance_data.get('content_comparison')
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 💬 Sentiment Analysis Insights")
            
            if sentiment_comparison is not None and not sentiment_comparison.empty:
                best_sentiment = sentiment_comparison[sentiment_comparison['Best Model']].iloc[0]
                
                st.info(f"""
                **Champion Model:** {best_sentiment['Model']}
                
                **Key Strengths:**
                - F1 Score: {best_sentiment['F1 Score']:.3f}
                - Cross-validation Accuracy: {best_sentiment['CV Accuracy']:.3f}
                - Balanced Precision-Recall: {best_sentiment['Precision']:.3f} / {best_sentiment['Recall']:.3f}
                
                **Recommendation:** This model shows excellent balance between precision and recall, 
                making it reliable for production deployment in PDRM social media sentiment monitoring.
                """)
                
                # Performance interpretation
                f1_score = best_sentiment['F1 Score']
                if f1_score >= 0.85:
                    st.success("🎆 **Excellent Performance** - Ready for production deployment")
                elif f1_score >= 0.75:
                    st.warning("🔶 **Good Performance** - Consider fine-tuning with more data")
                else:
                    st.error("⚠️ **Needs Improvement** - Recommend data augmentation and feature engineering")
        
        with col2:
            st.markdown("#### 📊 Content Classification Insights")
            
            if content_comparison is not None and not content_comparison.empty:
                best_content = content_comparison[content_comparison['Best Model']].iloc[0]
                
                st.info(f"""
                **Champion Model:** {best_content['Model']}
                
                **Key Strengths:**
                - F1 Score: {best_content['F1 Score']:.3f}
                - Cross-validation Accuracy: {best_content['CV Accuracy']:.3f}
                - Balanced Precision-Recall: {best_content['Precision']:.3f} / {best_content['Recall']:.3f}
                
                **Recommendation:** This model effectively categorizes PDRM-related content, 
                enabling automated classification of complaints, compliments, incidents, and general posts.
                """)
                
                # Performance interpretation
                f1_score = best_content['F1 Score']
                if f1_score >= 0.85:
                    st.success("🎆 **Excellent Performance** - Ready for production deployment")
                elif f1_score >= 0.75:
                    st.warning("🔶 **Good Performance** - Consider fine-tuning with more data")
                else:
                    st.error("⚠️ **Needs Improvement** - Recommend data augmentation and feature engineering")
        
        # Overall system recommendations
        st.markdown("#### 🏁 Overall System Recommendations")
        
        recommendations = []
        
        # Check overall performance
        if sentiment_comparison is not None and content_comparison is not None:
            avg_sentiment_f1 = sentiment_comparison['F1 Score'].mean()
            avg_content_f1 = content_comparison['F1 Score'].mean()
            
            if avg_sentiment_f1 > 0.80 and avg_content_f1 > 0.80:
                recommendations.append("🎆 **Deploy to Production**: Both models show excellent performance across all metrics")
            
            if avg_sentiment_f1 < 0.75 or avg_content_f1 < 0.75:
                recommendations.append("📋 **Data Enhancement**: Consider collecting more training data for underperforming categories")
            
            # Check cross-validation stability
            high_cv_std = (sentiment_comparison['CV Std'] > 0.05).any() or (content_comparison['CV Std'] > 0.05).any()
            if high_cv_std:
                recommendations.append("⚙️ **Model Stability**: Some models show high variance - consider ensemble methods")
            
            recommendations.append("🔄 **Continuous Learning**: Implement periodic retraining with new PDRM social media data")
            recommendations.append("📈 **Monitor Drift**: Set up performance monitoring to detect model degradation over time")
        
        for i, rec in enumerate(recommendations, 1):
            st.markdown(f"{i}. {rec}")
        
        # Technical specifications
        with st.expander("🔧 Technical Specifications"):
            st.markdown("""
            **Model Architecture:**
            - **Sentiment Analysis**: 3 models (Naive Bayes, SVM Linear, Logistic Regression)
            - **Content Classification**: 3 models (SVM RBF, Random Forest, Naive Bayes)
            
            **Feature Engineering:**
            - TF-IDF Vectorization with n-gram analysis
            - Malaysian context-aware preprocessing
            - PDRM-specific term preservation
            
            **Evaluation Methodology:**
            - Stratified K-Fold Cross-Validation (k=5)
            - Comprehensive metrics: Accuracy, Precision, Recall, F1-Score
            - Best model selection based on F1-Score for balanced performance
            
            **Production Deployment:**
            - Champion models automatically selected for prediction
            - Real-time inference capability
            - Scalable architecture for high-volume social media processing
            """)
    
    def render_no_data_state(self):
        """Render state when no ML performance data is available"""
        st.markdown("""
        <div style="
            text-align: center;
            padding: 3rem 1rem;
            background-color: #f8f9fa;
            border-radius: 10px;
            border: 2px dashed #dee2e6;
        ">
            <h3 style="color: #6c757d; margin-bottom: 1rem;">🤖 ML Models Performance Dashboard</h3>
            <p style="color: #6c757d; margin-bottom: 2rem; font-size: 1.1rem;">
                No performance data available yet. Train the ML models first to see comprehensive performance analysis.
            </p>
            <div style="
                background: white;
                padding: 1.5rem;
                border-radius: 8px;
                margin: 1rem 0;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            ">
                <h4 style="color: #495057; margin-bottom: 1rem;">What you'll see after training:</h4>
                <ul style="text-align: left; display: inline-block; color: #6c757d;">
                    <li>📊 Model performance comparisons</li>
                    <li>💬 Sentiment analysis model evaluation</li>
                    <li>📊 Content classification model metrics</li>
                    <li>📈 Interactive performance charts</li>
                    <li>💡 Model recommendations and insights</li>
                    <li>🏆 Champion model identification</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)

def render_ml_performance_dashboard(performance_data: Dict = None):
    """Main function to render ML performance dashboard"""
    dashboard = MLPerformanceDashboard()
    
    if performance_data and performance_data.get('training_summary'):
        dashboard.render_performance_overview(performance_data)
    else:
        dashboard.render_no_data_state()