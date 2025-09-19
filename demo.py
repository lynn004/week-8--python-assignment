"""
Demo script for CORD-19 Data Analysis Project
This script demonstrates the main functionality without requiring the full dataset
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime, timedelta
import random

def create_demo_data():
    """Create a small demo dataset for demonstration purposes"""
    print("Creating demo dataset...")
    
    # Sample data
    titles = [
        "COVID-19 vaccination strategies in healthcare workers",
        "SARS-CoV-2 transmission dynamics in schools",
        "Coronavirus pandemic impact on mental health",
        "COVID-19 treatment protocols and outcomes",
        "SARS-CoV-2 molecular analysis and variants",
        "Pandemic response strategies across countries",
        "COVID-19 vaccine development and efficacy",
        "Coronavirus prevention measures effectiveness",
        "SARS-CoV-2 immunity and reinfection",
        "COVID-19 clinical trials and drug therapy"
    ]
    
    journals = ["Nature", "Science", "The Lancet", "NEJM", "JAMA", "BMJ", "Cell"]
    sources = ["PMC", "Elsevier", "Springer", "Wiley"]
    
    # Generate demo data
    data = []
    for i in range(100):
        title = random.choice(titles) + f" - Study {i+1}"
        abstract = f"This study investigates COVID-19 related topics in healthcare settings. " * 10
        
        # Random date between 2020-2023
        start_date = datetime(2020, 1, 1)
        random_days = random.randint(0, 1460)  # ~4 years
        publish_date = start_date + timedelta(days=random_days)
        
        data.append({
            'cord_uid': f"demo_{i:03d}",
            'title': title,
            'abstract': abstract,
            'authors': f"Author {i+1}",
            'journal': random.choice(journals),
            'publish_time': publish_date.strftime('%Y-%m-%d'),
            'source_x': random.choice(sources),
            'doi': f"10.1000/demo.{i:03d}"
        })
    
    return pd.DataFrame(data)

def demo_analysis():
    """Demonstrate the analysis capabilities"""
    print("🔬 CORD-19 Data Analysis Demo")
    print("=" * 50)
    
    # Create demo data
    df = create_demo_data()
    print(f"Demo dataset created with {len(df)} papers")
    
    # Basic exploration
    print(f"\nDataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    # Process dates
    df['publish_time'] = pd.to_datetime(df['publish_time'])
    df['year'] = df['publish_time'].dt.year
    df['month'] = df['publish_time'].dt.month
    
    # Add analysis columns
    df['title_length'] = df['title'].str.len()
    df['abstract_length'] = df['abstract'].str.len()
    
    # Analysis
    print(f"\nYear range: {df['year'].min()}-{df['year'].max()}")
    
    # Yearly counts
    yearly_counts = df['year'].value_counts().sort_index()
    print("\nPublications by year:")
    for year, count in yearly_counts.items():
        print(f"  {year}: {count} papers")
    
    # Top journals
    journal_counts = df['journal'].value_counts()
    print(f"\nTop journals:")
    for journal, count in journal_counts.head(5).items():
        print(f"  {journal}: {count} papers")
    
    # COVID-19 papers
    covid_papers = df['title'].str.contains('COVID-19|covid', case=False).sum()
    print(f"\nCOVID-19 related papers: {covid_papers} ({covid_papers/len(df)*100:.1f}%)")
    
    # Create a simple visualization
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.bar(yearly_counts.index, yearly_counts.values, color='skyblue')
    plt.title('Publications by Year')
    plt.xlabel('Year')
    plt.ylabel('Number of Papers')
    
    plt.subplot(1, 2, 2)
    plt.bar(range(len(journal_counts)), journal_counts.values, color='lightcoral')
    plt.title('Publications by Journal')
    plt.xlabel('Journal')
    plt.ylabel('Number of Papers')
    plt.xticks(range(len(journal_counts)), journal_counts.index, rotation=45)
    
    plt.tight_layout()
    plt.savefig('demo_analysis.png', dpi=150, bbox_inches='tight')
    plt.show()
    
    print(f"\n✅ Demo completed successfully!")
    print(f"Visualization saved as 'demo_analysis.png'")
    print(f"\nTo run the full analysis:")
    print(f"  1. Download metadata.csv from Kaggle")
    print(f"  2. Run: python cord19_analysis.py")
    print(f"  3. Launch Streamlit app: streamlit run streamlit_app.py")

if __name__ == "__main__":
    demo_analysis()
