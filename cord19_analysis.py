"""
CORD-19 Data Analysis Script
This script performs comprehensive analysis of the CORD-19 research dataset
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter
import re
from wordcloud import WordCloud
import warnings
warnings.filterwarnings('ignore')

class CORD19Analyzer:
    """Main class for CORD-19 data analysis"""
    
    def __init__(self, data_path):
        """Initialize the analyzer with data path"""
        self.data_path = data_path
        self.df = None
        self.cleaned_df = None
        
    def load_data(self):
        """Load the CORD-19 metadata dataset"""
        try:
            print("Loading CORD-19 metadata...")
            self.df = pd.read_csv(self.data_path)
            print(f"Data loaded successfully! Shape: {self.df.shape}")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def basic_exploration(self):
        """Perform basic data exploration"""
        if self.df is None:
            print("Please load data first!")
            return
            
        print("\n" + "="*50)
        print("BASIC DATA EXPLORATION")
        print("="*50)
        
        # Basic information
        print(f"Dataset shape: {self.df.shape}")
        print(f"Number of rows: {self.df.shape[0]:,}")
        print(f"Number of columns: {self.df.shape[1]}")
        
        # Column information
        print("\nColumn names and data types:")
        print(self.df.dtypes)
        
        # Missing values
        print("\nMissing values per column:")
        missing_values = self.df.isnull().sum()
        missing_percentage = (missing_values / len(self.df)) * 100
        missing_df = pd.DataFrame({
            'Missing Count': missing_values,
            'Missing Percentage': missing_percentage
        }).sort_values('Missing Count', ascending=False)
        print(missing_df[missing_df['Missing Count'] > 0])
        
        # First few rows
        print("\nFirst 5 rows:")
        print(self.df.head())
        
    def clean_data(self):
        """Clean and prepare the data for analysis"""
        if self.df is None:
            print("Please load data first!")
            return
            
        print("\n" + "="*50)
        print("DATA CLEANING")
        print("="*50)
        
        self.cleaned_df = self.df.copy()
        
        # Handle publication date
        if 'publish_time' in self.cleaned_df.columns:
            print("Processing publication dates...")
            self.cleaned_df['publish_time'] = pd.to_datetime(self.cleaned_df['publish_time'], errors='coerce')
            self.cleaned_df['year'] = self.cleaned_df['publish_time'].dt.year
            self.cleaned_df['month'] = self.cleaned_df['publish_time'].dt.month
            
        # Handle missing titles and abstracts
        print("Handling missing titles and abstracts...")
        initial_count = len(self.cleaned_df)
        self.cleaned_df = self.cleaned_df.dropna(subset=['title'])
        print(f"Removed {initial_count - len(self.cleaned_df)} rows with missing titles")
        
        # Fill missing abstracts with empty string
        self.cleaned_df['abstract'] = self.cleaned_df['abstract'].fillna('')
        
        # Create additional columns
        print("Creating additional analysis columns...")
        self.cleaned_df['title_length'] = self.cleaned_df['title'].str.len()
        self.cleaned_df['abstract_length'] = self.cleaned_df['abstract'].str.len()
        self.cleaned_df['title_word_count'] = self.cleaned_df['title'].str.split().str.len()
        self.cleaned_df['abstract_word_count'] = self.cleaned_df['abstract'].str.split().str.len()
        
        # Filter for recent years (2019-2023)
        if 'year' in self.cleaned_df.columns:
            self.cleaned_df = self.cleaned_df[
                (self.cleaned_df['year'] >= 2019) & 
                (self.cleaned_df['year'] <= 2023)
            ]
            
        print(f"Final cleaned dataset shape: {self.cleaned_df.shape}")
        
    def analyze_publication_trends(self):
        """Analyze publication trends over time"""
        if self.cleaned_df is None:
            print("Please clean data first!")
            return
            
        print("\n" + "="*50)
        print("PUBLICATION TRENDS ANALYSIS")
        print("="*50)
        
        # Yearly publication counts
        if 'year' in self.cleaned_df.columns:
            yearly_counts = self.cleaned_df['year'].value_counts().sort_index()
            print("Publications by year:")
            for year, count in yearly_counts.items():
                print(f"{year}: {count:,} papers")
                
        # Monthly trends for 2020-2021
        if 'month' in self.cleaned_df.columns:
            monthly_2020 = self.cleaned_df[self.cleaned_df['year'] == 2020]['month'].value_counts().sort_index()
            monthly_2021 = self.cleaned_df[self.cleaned_df['year'] == 2021]['month'].value_counts().sort_index()
            
            print("\nMonthly publications in 2020:")
            for month, count in monthly_2020.items():
                print(f"Month {month}: {count:,} papers")
                
    def analyze_journals(self):
        """Analyze top publishing journals"""
        if self.cleaned_df is None:
            print("Please clean data first!")
            return
            
        print("\n" + "="*50)
        print("JOURNAL ANALYSIS")
        print("="*50)
        
        if 'journal' in self.cleaned_df.columns:
            # Top journals
            journal_counts = self.cleaned_df['journal'].value_counts().head(20)
            print("Top 20 journals by publication count:")
            for journal, count in journal_counts.items():
                if pd.notna(journal):
                    print(f"{journal}: {count:,} papers")
                    
        if 'source_x' in self.cleaned_df.columns:
            # Top sources
            source_counts = self.cleaned_df['source_x'].value_counts().head(10)
            print("\nTop 10 sources by publication count:")
            for source, count in source_counts.items():
                if pd.notna(source):
                    print(f"{source}: {count:,} papers")
                    
    def analyze_title_words(self):
        """Analyze most frequent words in titles"""
        if self.cleaned_df is None:
            print("Please clean data first!")
            return
            
        print("\n" + "="*50)
        print("TITLE WORD ANALYSIS")
        print("="*50)
        
        # Combine all titles
        all_titles = ' '.join(self.cleaned_df['title'].dropna().astype(str))
        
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
        
        # Count word frequency
        word_counts = Counter(words)
        top_words = word_counts.most_common(30)
        
        print("Top 30 most frequent words in titles:")
        for word, count in top_words:
            print(f"{word}: {count:,}")
            
    def create_visualizations(self):
        """Create comprehensive visualizations"""
        if self.cleaned_df is None:
            print("Please clean data first!")
            return
            
        print("\n" + "="*50)
        print("CREATING VISUALIZATIONS")
        print("="*50)
        
        # Set style
        plt.style.use('seaborn-v0_8')
        fig = plt.figure(figsize=(20, 15))
        
        # 1. Publications by year
        if 'year' in self.cleaned_df.columns:
            plt.subplot(2, 3, 1)
            yearly_counts = self.cleaned_df['year'].value_counts().sort_index()
            plt.bar(yearly_counts.index, yearly_counts.values, color='skyblue', edgecolor='navy')
            plt.title('Publications by Year', fontsize=14, fontweight='bold')
            plt.xlabel('Year')
            plt.ylabel('Number of Publications')
            plt.xticks(rotation=45)
            
        # 2. Top journals
        if 'journal' in self.cleaned_df.columns:
            plt.subplot(2, 3, 2)
            journal_counts = self.cleaned_df['journal'].value_counts().head(10)
            plt.barh(range(len(journal_counts)), journal_counts.values, color='lightcoral')
            plt.yticks(range(len(journal_counts)), [j[:30] + '...' if len(j) > 30 else j 
                       for j in journal_counts.index])
            plt.title('Top 10 Journals', fontsize=14, fontweight='bold')
            plt.xlabel('Number of Publications')
            
        # 3. Title length distribution
        plt.subplot(2, 3, 3)
        plt.hist(self.cleaned_df['title_length'], bins=50, color='lightgreen', edgecolor='black', alpha=0.7)
        plt.title('Distribution of Title Lengths', fontsize=14, fontweight='bold')
        plt.xlabel('Title Length (characters)')
        plt.ylabel('Frequency')
        
        # 4. Abstract length distribution
        plt.subplot(2, 3, 4)
        plt.hist(self.cleaned_df['abstract_length'], bins=50, color='gold', edgecolor='black', alpha=0.7)
        plt.title('Distribution of Abstract Lengths', fontsize=14, fontweight='bold')
        plt.xlabel('Abstract Length (characters)')
        plt.ylabel('Frequency')
        
        # 5. Monthly trends (2020-2021)
        if 'month' in self.cleaned_df.columns:
            plt.subplot(2, 3, 5)
            monthly_2020 = self.cleaned_df[self.cleaned_df['year'] == 2020]['month'].value_counts().sort_index()
            monthly_2021 = self.cleaned_df[self.cleaned_df['year'] == 2021]['month'].value_counts().sort_index()
            
            months = range(1, 13)
            plt.plot(months, [monthly_2020.get(m, 0) for m in months], 
                    marker='o', label='2020', linewidth=2)
            plt.plot(months, [monthly_2021.get(m, 0) for m in months], 
                    marker='s', label='2021', linewidth=2)
            plt.title('Monthly Publication Trends', fontsize=14, fontweight='bold')
            plt.xlabel('Month')
            plt.ylabel('Number of Publications')
            plt.legend()
            plt.xticks(months)
            
        # 6. Top sources
        if 'source_x' in self.cleaned_df.columns:
            plt.subplot(2, 3, 6)
            source_counts = self.cleaned_df['source_x'].value_counts().head(8)
            plt.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%', startangle=90)
            plt.title('Publications by Source', fontsize=14, fontweight='bold')
            
        plt.tight_layout()
        plt.savefig('cord19_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # Create word cloud
        print("Creating word cloud...")
        all_titles = ' '.join(self.cleaned_df['title'].dropna().astype(str))
        wordcloud = WordCloud(width=800, height=400, background_color='white',
                            max_words=100, colormap='viridis').generate(all_titles)
        
        plt.figure(figsize=(12, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title('Most Frequent Words in Paper Titles', fontsize=16, fontweight='bold')
        plt.savefig('wordcloud.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    def generate_summary_report(self):
        """Generate a summary report of findings"""
        if self.cleaned_df is None:
            print("Please clean data first!")
            return
            
        print("\n" + "="*60)
        print("SUMMARY REPORT")
        print("="*60)
        
        print(f"Total papers analyzed: {len(self.cleaned_df):,}")
        
        if 'year' in self.cleaned_df.columns:
            print(f"Year range: {self.cleaned_df['year'].min()}-{self.cleaned_df['year'].max()}")
            peak_year = self.cleaned_df['year'].mode()[0]
            print(f"Peak publication year: {peak_year}")
            
        if 'journal' in self.cleaned_df.columns:
            top_journal = self.cleaned_df['journal'].mode()[0]
            print(f"Most active journal: {top_journal}")
            
        avg_title_length = self.cleaned_df['title_length'].mean()
        avg_abstract_length = self.cleaned_df['abstract_length'].mean()
        
        print(f"Average title length: {avg_title_length:.1f} characters")
        print(f"Average abstract length: {avg_abstract_length:.1f} characters")
        
        # COVID-19 related papers
        covid_keywords = ['covid', 'sars-cov', 'coronavirus', 'pandemic']
        covid_papers = 0
        for keyword in covid_keywords:
            covid_papers += self.cleaned_df['title'].str.contains(keyword, case=False, na=False).sum()
            
        print(f"Papers with COVID-19 related terms: {covid_papers:,}")
        print(f"Percentage of COVID-19 papers: {(covid_papers/len(self.cleaned_df)*100):.1f}%")

def main():
    """Main function to run the analysis"""
    print("CORD-19 Dataset Analysis")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = CORD19Analyzer('metadata.csv')
    
    # Load and analyze data
    if analyzer.load_data():
        analyzer.basic_exploration()
        analyzer.clean_data()
        analyzer.analyze_publication_trends()
        analyzer.analyze_journals()
        analyzer.analyze_title_words()
        analyzer.create_visualizations()
        analyzer.generate_summary_report()
        
        print("\nAnalysis completed successfully!")
        print("Visualizations saved as 'cord19_analysis.png' and 'wordcloud.png'")
    else:
        print("Failed to load data. Please check if 'metadata.csv' exists.")

if __name__ == "__main__":
    main()
