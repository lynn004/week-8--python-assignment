"""
CORD-19 Data Explorer - Streamlit Application
Interactive web application for exploring COVID-19 research data
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re
import numpy as np
from wordcloud import WordCloud
import io
import base64

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the CORD-19 dataset"""
    try:
        df = pd.read_csv('metadata.csv')
        return df
    except FileNotFoundError:
        st.error("❌ metadata.csv file not found. Please ensure the file is in the same directory as this app.")
        return None

@st.cache_data
def clean_data(df):
    """Clean and prepare the data for analysis"""
    if df is None:
        return None
        
    cleaned_df = df.copy()
    
    # Handle publication date
    if 'publish_time' in cleaned_df.columns:
        cleaned_df['publish_time'] = pd.to_datetime(cleaned_df['publish_time'], errors='coerce')
        cleaned_df['year'] = cleaned_df['publish_time'].dt.year
        cleaned_df['month'] = cleaned_df['publish_time'].dt.month
    
    # Handle missing data
    cleaned_df = cleaned_df.dropna(subset=['title'])
    cleaned_df['abstract'] = cleaned_df['abstract'].fillna('')
    
    # Create additional columns
    cleaned_df['title_length'] = cleaned_df['title'].str.len()
    cleaned_df['abstract_length'] = cleaned_df['abstract'].str.len()
    cleaned_df['title_word_count'] = cleaned_df['title'].str.split().str.len()
    cleaned_df['abstract_word_count'] = cleaned_df['abstract'].str.split().str.len()
    
    # Filter for recent years
    if 'year' in cleaned_df.columns:
        cleaned_df = cleaned_df[
            (cleaned_df['year'] >= 2019) & 
            (cleaned_df['year'] <= 2023)
        ]
    
    return cleaned_df

def create_word_cloud(titles):
    """Create a word cloud from paper titles"""
    if titles.empty:
        return None
        
    # Combine all titles
    all_titles = ' '.join(titles.dropna().astype(str))
    
    # Clean and tokenize
    words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
    
    # Remove common stop words
    stop_words = {'the', 'and', 'for', 'are', 'with', 'this', 'that', 'from', 'they', 'have',
                 'been', 'has', 'had', 'were', 'said', 'each', 'which', 'their', 'time', 'will',
                 'about', 'would', 'there', 'could', 'other', 'more', 'very', 'what', 'know',
                 'just', 'first', 'also', 'after', 'back', 'well', 'way', 'even', 'much', 'any',
                 'most', 'some', 'these', 'our', 'can', 'such', 'into', 'than', 'its', 'only',
                 'over', 'think', 'also', 'where', 'much', 'before', 'great', 'through', 'many',
                 'should', 'because', 'does', 'during', 'between', 'never', 'under', 'while'}
    
    words = [word for word in words if word not in stop_words]
    
    if len(words) == 0:
        return None
        
    # Create word cloud
    wordcloud = WordCloud(width=800, height=400, background_color='white',
                        max_words=100, colormap='viridis').generate(' '.join(words))
    
    return wordcloud

def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<h1 class="main-header">🔬 CORD-19 Data Explorer</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive exploration of COVID-19 research papers")
    
    # Load data
    df = load_data()
    if df is None:
        return
        
    # Clean data
    cleaned_df = clean_data(df)
    if cleaned_df is None:
        return
    
    # Sidebar filters
    st.sidebar.header("📊 Filters & Controls")
    
    # Year filter
    if 'year' in cleaned_df.columns:
        years = sorted(cleaned_df['year'].dropna().unique())
        selected_years = st.sidebar.multiselect(
            "Select Years",
            options=years,
            default=years[-3:] if len(years) >= 3 else years,
            help="Choose which years to include in the analysis"
        )
        
        if selected_years:
            filtered_df = cleaned_df[cleaned_df['year'].isin(selected_years)]
        else:
            filtered_df = cleaned_df
    else:
        filtered_df = cleaned_df
        selected_years = []
    
    # Journal filter
    if 'journal' in filtered_df.columns:
        journals = filtered_df['journal'].dropna().unique()
        top_journals = filtered_df['journal'].value_counts().head(20).index.tolist()
        selected_journals = st.sidebar.multiselect(
            "Select Journals",
            options=journals,
            default=top_journals[:5],
            help="Choose which journals to include"
        )
        
        if selected_journals:
            filtered_df = filtered_df[filtered_df['journal'].isin(selected_journals)]
    
    # Minimum title length filter
    min_title_length = st.sidebar.slider(
        "Minimum Title Length",
        min_value=0,
        max_value=int(filtered_df['title_length'].quantile(0.9)),
        value=0,
        help="Filter papers by minimum title length"
    )
    
    filtered_df = filtered_df[filtered_df['title_length'] >= min_title_length]
    
    # Main content
    # Overview metrics
    st.header("📈 Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Papers", f"{len(filtered_df):,}")
    
    with col2:
        if 'year' in filtered_df.columns:
            peak_year = filtered_df['year'].mode().iloc[0] if len(filtered_df) > 0 else "N/A"
            st.metric("Peak Year", peak_year)
        else:
            st.metric("Avg Title Length", f"{filtered_df['title_length'].mean():.0f}")
    
    with col3:
        if 'journal' in filtered_df.columns:
            unique_journals = filtered_df['journal'].nunique()
            st.metric("Unique Journals", unique_journals)
        else:
            st.metric("Avg Abstract Length", f"{filtered_df['abstract_length'].mean():.0f}")
    
    with col4:
        covid_papers = 0
        covid_keywords = ['covid', 'sars-cov', 'coronavirus', 'pandemic']
        for keyword in covid_keywords:
            covid_papers += filtered_df['title'].str.contains(keyword, case=False, na=False).sum()
        st.metric("COVID-19 Papers", f"{covid_papers:,}")
    
    # Charts section
    st.header("📊 Visualizations")
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["📅 Time Trends", "📚 Journals & Sources", "📝 Content Analysis", "☁️ Word Cloud"])
    
    with tab1:
        st.subheader("Publication Trends Over Time")
        
        if 'year' in filtered_df.columns:
            # Yearly trends
            yearly_counts = filtered_df['year'].value_counts().sort_index()
            
            fig = px.bar(
                x=yearly_counts.index,
                y=yearly_counts.values,
                title="Publications by Year",
                labels={'x': 'Year', 'y': 'Number of Publications'},
                color=yearly_counts.values,
                color_continuous_scale='Blues'
            )
            fig.update_layout(showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            
            # Monthly trends
            if 'month' in filtered_df.columns and len(selected_years) >= 2:
                st.subheader("Monthly Publication Trends")
                
                monthly_data = []
                for year in selected_years:
                    year_data = filtered_df[filtered_df['year'] == year]
                    monthly_counts = year_data['month'].value_counts().sort_index()
                    for month in range(1, 13):
                        monthly_data.append({
                            'Month': month,
                            'Year': year,
                            'Count': monthly_counts.get(month, 0)
                        })
                
                monthly_df = pd.DataFrame(monthly_data)
                fig = px.line(
                    monthly_df,
                    x='Month',
                    y='Count',
                    color='Year',
                    title="Monthly Publication Trends",
                    markers=True
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Journal and Source Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if 'journal' in filtered_df.columns:
                journal_counts = filtered_df['journal'].value_counts().head(15)
                
                fig = px.bar(
                    x=journal_counts.values,
                    y=journal_counts.index,
                    orientation='h',
                    title="Top 15 Journals",
                    labels={'x': 'Number of Publications', 'y': 'Journal'},
                    color=journal_counts.values,
                    color_continuous_scale='Reds'
                )
                fig.update_layout(height=500)
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            if 'source_x' in filtered_df.columns:
                source_counts = filtered_df['source_x'].value_counts().head(10)
                
                fig = px.pie(
                    values=source_counts.values,
                    names=source_counts.index,
                    title="Publications by Source"
                )
                st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Content Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Title length distribution
            fig = px.histogram(
                filtered_df,
                x='title_length',
                nbins=50,
                title="Distribution of Title Lengths",
                labels={'title_length': 'Title Length (characters)', 'count': 'Frequency'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Abstract length distribution
            fig = px.histogram(
                filtered_df,
                x='abstract_length',
                nbins=50,
                title="Distribution of Abstract Lengths",
                labels={'abstract_length': 'Abstract Length (characters)', 'count': 'Frequency'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Word frequency analysis
        st.subheader("Most Frequent Words in Titles")
        
        # Get top words
        all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
        words = re.findall(r'\b[a-zA-Z]{3,}\b', all_titles.lower())
        
        stop_words = {'the', 'and', 'for', 'are', 'with', 'this', 'that', 'from', 'they', 'have',
                     'been', 'has', 'had', 'were', 'said', 'each', 'which', 'their', 'time', 'will',
                     'about', 'would', 'there', 'could', 'other', 'more', 'very', 'what', 'know',
                     'just', 'first', 'also', 'after', 'back', 'well', 'way', 'even', 'much', 'any',
                     'most', 'some', 'these', 'our', 'can', 'such', 'into', 'than', 'its', 'only',
                     'over', 'think', 'also', 'where', 'much', 'before', 'great', 'through', 'many',
                     'should', 'because', 'does', 'during', 'between', 'never', 'under', 'while'}
        
        words = [word for word in words if word not in stop_words]
        word_counts = Counter(words)
        top_words = word_counts.most_common(20)
        
        if top_words:
            words_df = pd.DataFrame(top_words, columns=['Word', 'Count'])
            fig = px.bar(
                words_df,
                x='Count',
                y='Word',
                orientation='h',
                title="Top 20 Most Frequent Words",
                color='Count',
                color_continuous_scale='Greens'
            )
            fig.update_layout(height=600)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.subheader("Word Cloud of Paper Titles")
        
        # Create word cloud
        wordcloud = create_word_cloud(filtered_df['title'])
        
        if wordcloud:
            fig, ax = plt.subplots(figsize=(12, 6))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            ax.set_title('Most Frequent Words in Paper Titles', fontsize=16, fontweight='bold')
            
            st.pyplot(fig)
        else:
            st.warning("No titles available to create word cloud.")
    
    # Data sample section
    st.header("📋 Sample Data")
    
    # Show sample of the filtered data
    st.subheader("Sample of Filtered Papers")
    
    display_columns = ['title', 'year', 'journal', 'source_x']
    available_columns = [col for col in display_columns if col in filtered_df.columns]
    
    if available_columns:
        sample_data = filtered_df[available_columns].head(20)
        st.dataframe(sample_data, use_container_width=True)
        
        # Download button
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv,
            file_name=f"cord19_filtered_{len(filtered_df)}_papers.csv",
            mime="text/csv"
        )
    else:
        st.warning("No data available for the selected filters.")
    
    # Footer
    st.markdown("---")
    st.markdown("### 📚 About CORD-19")
    st.markdown("""
    The CORD-19 dataset is a resource of over 500,000 scholarly articles about COVID-19, SARS-CoV-2, and related coronaviruses.
    This interactive dashboard allows you to explore the dataset and discover insights about COVID-19 research trends.
    
    **Dataset Source:** [Allen Institute for AI](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
    """)

if __name__ == "__main__":
    main()
