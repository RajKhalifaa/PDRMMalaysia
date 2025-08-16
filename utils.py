import pandas as pd
import numpy as np
from datetime import datetime
import io

def format_number(number):
    """Format numbers for display (e.g., 1000 -> 1K, 1000000 -> 1M)"""
    if pd.isna(number):
        return "0"
    
    number = float(number)
    
    if number >= 1_000_000:
        return f"{number/1_000_000:.1f}M"
    elif number >= 1_000:
        return f"{number/1_000:.1f}K"
    else:
        return f"{number:.0f}"

def calculate_engagement_rate(data):
    """Calculate engagement rate based on followers and engagement"""
    if 'followers' in data.columns and 'engagement_score' in data.columns:
        # Avoid division by zero
        data['engagement_rate'] = np.where(
            data['followers'] > 0,
            (data['engagement_score'] / data['followers']) * 100,
            0
        )
        return data['engagement_rate'].mean()
    return 0

def export_to_csv(data):
    """Export dataframe to CSV format for download"""
    if data is None or len(data) == 0:
        return ""
    
    # Create a copy to avoid modifying original data
    export_data = data.copy()
    
    # Format timestamp for export
    export_data['timestamp'] = pd.to_datetime(export_data['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
    
    # Select relevant columns for export
    export_columns = [
        'post_id', 'platform', 'content', 'timestamp', 'sentiment', 'category',
        'location', 'username', 'followers', 'user_type', 'verified',
        'likes', 'shares', 'comments', 'engagement_score'
    ]
    
    # Only include columns that exist in the data
    available_columns = [col for col in export_columns if col in export_data.columns]
    export_data = export_data[available_columns]
    
    # Convert to CSV
    output = io.StringIO()
    export_data.to_csv(output, index=False, encoding='utf-8')
    return output.getvalue()

def calculate_sentiment_trend(data, days=7):
    """Calculate sentiment trend over specified number of days"""
    if data is None or len(data) == 0:
        return {"trend": "stable", "change": 0}
    
    # Convert timestamp to datetime
    data_copy = data.copy()
    data_copy['date'] = pd.to_datetime(data_copy['timestamp']).dt.date
    
    # Get recent data
    recent_date = data_copy['date'].max()
    start_date = recent_date - pd.Timedelta(days=days)
    recent_data = data_copy[data_copy['date'] >= start_date]
    
    if len(recent_data) == 0:
        return {"trend": "stable", "change": 0}
    
    # Calculate daily positive sentiment percentage
    daily_sentiment = recent_data.groupby('date')['sentiment'].apply(
        lambda x: (x == 'positive').mean() * 100
    ).sort_index()
    
    if len(daily_sentiment) < 2:
        return {"trend": "stable", "change": 0}
    
    # Calculate trend
    first_half = daily_sentiment.iloc[:len(daily_sentiment)//2].mean()
    second_half = daily_sentiment.iloc[len(daily_sentiment)//2:].mean()
    change = second_half - first_half
    
    if abs(change) < 2:  # Less than 2% change
        trend = "stable"
    elif change > 0:
        trend = "improving"
    else:
        trend = "declining"
    
    return {"trend": trend, "change": change}

def get_peak_activity_hours(data):
    """Analyze peak activity hours from timestamp data"""
    if data is None or len(data) == 0:
        return []
    
    data_copy = data.copy()
    data_copy['hour'] = pd.to_datetime(data_copy['timestamp']).dt.hour
    
    # Count posts by hour
    hourly_activity = data_copy.groupby('hour').size().sort_values(ascending=False)
    
    # Get top 3 peak hours
    peak_hours = hourly_activity.head(3).index.tolist()
    
    return peak_hours

def calculate_virality_score(data):
    """Calculate virality score based on engagement and sharing patterns"""
    if data is None or len(data) == 0:
        return 0
    
    # Normalize engagement scores
    max_engagement = data['engagement_score'].max()
    if max_engagement == 0:
        return 0
    
    normalized_engagement = data['engagement_score'] / max_engagement
    
    # Calculate sharing ratio (shares vs total engagement)
    if 'shares' in data.columns:
        total_interactions = data['likes'] + data['comments'] + data['shares']
        share_ratio = np.where(total_interactions > 0, data['shares'] / total_interactions, 0)
        
        # Virality score combines high engagement with high sharing
        virality_scores = normalized_engagement * (1 + share_ratio)
        return virality_scores.mean()
    
    return normalized_engagement.mean()

def detect_anomalies(data, column='engagement_score', threshold=2):
    """Detect anomalies in data using statistical methods"""
    if data is None or len(data) == 0 or column not in data.columns:
        return []
    
    # Calculate z-scores
    mean_val = data[column].mean()
    std_val = data[column].std()
    
    if std_val == 0:
        return []
    
    z_scores = np.abs((data[column] - mean_val) / std_val)
    
    # Find anomalies
    anomaly_indices = data[z_scores > threshold].index.tolist()
    
    return anomaly_indices

def generate_summary_insights(data):
    """Generate automated insights from the data"""
    if data is None or len(data) == 0:
        return []
    
    insights = []
    
    # Sentiment insights
    sentiment_counts = data['sentiment'].value_counts()
    dominant_sentiment = sentiment_counts.index[0]
    sentiment_pct = (sentiment_counts.iloc[0] / len(data)) * 100
    
    insights.append(f"📊 {dominant_sentiment.title()} sentiment dominates with {sentiment_pct:.1f}% of mentions")
    
    # Platform insights
    platform_counts = data['platform'].value_counts()
    top_platform = platform_counts.index[0]
    platform_pct = (platform_counts.iloc[0] / len(data)) * 100
    
    insights.append(f"📱 {top_platform} generates {platform_pct:.1f}% of all mentions")
    
    # Engagement insights
    avg_engagement = data['engagement_score'].mean()
    high_engagement_threshold = data['engagement_score'].quantile(0.9)
    high_engagement_count = len(data[data['engagement_score'] > high_engagement_threshold])
    
    insights.append(f"💬 Average engagement: {format_number(avg_engagement)}, with {high_engagement_count} high-impact posts")
    
    # Time-based insights
    data_copy = data.copy()
    data_copy['hour'] = pd.to_datetime(data_copy['timestamp']).dt.hour
    peak_hours = get_peak_activity_hours(data)
    
    if peak_hours:
        insights.append(f"⏰ Peak activity hours: {', '.join([f'{h}:00' for h in peak_hours[:2]])}")
    
    # Location insights
    if 'location' in data.columns:
        top_location = data['location'].value_counts().index[0]
        location_count = data['location'].value_counts().iloc[0]
        
        insights.append(f"🗺️ Most mentions from {top_location} ({location_count} posts)")
    
    # Negative sentiment alert
    negative_count = sentiment_counts.get('negative', 0)
    if negative_count > len(data) * 0.3:  # More than 30% negative
        insights.append(f"⚠️ High negative sentiment detected: {negative_count} posts require attention")
    
    return insights

def calculate_response_priority(data):
    """Calculate response priority based on sentiment, engagement, and recency"""
    if data is None or len(data) == 0:
        return pd.Series([], dtype=float)
    
    data_copy = data.copy()
    
    # Convert timestamp to hours ago
    current_time = pd.to_datetime(datetime.now())
    data_copy['hours_ago'] = (current_time - pd.to_datetime(data_copy['timestamp'])).dt.total_seconds() / 3600
    
    # Calculate priority score
    priority_score = 0
    
    # Sentiment weight (negative gets higher priority)
    sentiment_weights = {'negative': 3, 'neutral': 1, 'positive': 0.5}
    priority_score += data_copy['sentiment'].map(sentiment_weights)
    
    # Engagement weight (normalized)
    max_engagement = data_copy['engagement_score'].max()
    if max_engagement > 0:
        engagement_weight = (data_copy['engagement_score'] / max_engagement) * 2
        priority_score += engagement_weight
    
    # Recency weight (more recent gets higher priority)
    recency_weight = np.maximum(0, 2 - (data_copy['hours_ago'] / 24))  # Decay over 2 days
    priority_score += recency_weight
    
    # Category weight
    category_weights = {'incident': 3, 'complaint': 2.5, 'general': 1, 'compliment': 0.5}
    if 'category' in data_copy.columns:
        priority_score += data_copy['category'].map(category_weights)
    
    return priority_score

def format_datetime(timestamp_str):
    """Format timestamp string for display"""
    try:
        dt = pd.to_datetime(timestamp_str)
        return dt.strftime('%Y-%m-%d %H:%M')
    except:
        return timestamp_str

def get_color_for_sentiment(sentiment):
    """Get color code for sentiment"""
    colors = {
        'positive': '#28a745',
        'neutral': '#6c757d',
        'negative': '#dc3545'
    }
    return colors.get(sentiment, '#6c757d')

def truncate_text(text, max_length=100):
    """Truncate text to specified length with ellipsis"""
    if pd.isna(text):
        return ""
    
    text = str(text)
    if len(text) <= max_length:
        return text
    
    return text[:max_length-3] + "..."
