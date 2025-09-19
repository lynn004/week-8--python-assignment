"""
Sample Data Generator for CORD-19 Analysis
This script creates a sample dataset for testing purposes when the full metadata.csv is not available
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_sample_data(num_papers=1000):
    """Generate a sample CORD-19 dataset for testing"""
    
    print(f"Generating sample dataset with {num_papers} papers...")
    
    # Sample titles with COVID-19 related terms
    title_templates = [
        "COVID-19 {}: A Comprehensive Study",
        "SARS-CoV-2 {} and Clinical Outcomes",
        "Coronavirus {} in Healthcare Settings",
        "Pandemic {}: Lessons Learned",
        "COVID-19 {} Treatment Protocols",
        "SARS-CoV-2 {} Transmission Dynamics",
        "Coronavirus {} Prevention Strategies",
        "Pandemic {} Response Analysis",
        "COVID-19 {} Vaccine Development",
        "SARS-CoV-2 {} Molecular Analysis"
    ]
    
    topic_words = [
        "vaccination", "treatment", "diagnosis", "prevention", "transmission",
        "immunity", "symptoms", "mortality", "risk factors", "epidemiology",
        "clinical trials", "drug therapy", "respiratory", "pulmonary", "cardiac",
        "neurological", "pediatric", "elderly", "immunocompromised", "healthcare workers",
        "mental health", "social distancing", "quarantine", "contact tracing",
        "ventilator", "ICU", "hospitalization", "outpatient", "telemedicine"
    ]
    
    # Sample journals
    journals = [
        "Nature", "Science", "The Lancet", "NEJM", "JAMA",
        "BMJ", "Cell", "Nature Medicine", "Science Translational Medicine",
        "PLOS ONE", "Scientific Reports", "Frontiers in Medicine",
        "Journal of Medical Virology", "Clinical Infectious Diseases",
        "Emerging Infectious Diseases", "Virology Journal",
        "BMC Medicine", "Medicine (Baltimore)", "Cureus", "Heliyon"
    ]
    
    # Sample sources
    sources = [
        "PMC", "Elsevier", "Springer", "Wiley", "Taylor & Francis",
        "Oxford University Press", "Cambridge University Press",
        "American Medical Association", "British Medical Journal",
        "Public Library of Science"
    ]
    
    # Generate sample data
    data = []
    
    for i in range(num_papers):
        # Generate title
        template = random.choice(title_templates)
        topic = random.choice(topic_words)
        title = template.format(topic)
        
        # Generate abstract (simplified)
        abstract_length = random.randint(100, 500)
        abstract = f"This study investigates {topic} in the context of COVID-19. " * (abstract_length // 50)
        
        # Generate publication date
        start_date = datetime(2019, 1, 1)
        end_date = datetime(2023, 12, 31)
        random_days = random.randint(0, (end_date - start_date).days)
        publish_date = start_date + timedelta(days=random_days)
        
        # Generate other fields
        journal = random.choice(journals)
        source = random.choice(sources)
        
        # Generate authors (simplified)
        num_authors = random.randint(1, 8)
        authors = [f"Author {j+1}" for j in range(num_authors)]
        authors_str = "; ".join(authors)
        
        data.append({
            'cord_uid': f"sample_{i:06d}",
            'title': title,
            'abstract': abstract,
            'authors': authors_str,
            'journal': journal,
            'publish_time': publish_date.strftime('%Y-%m-%d'),
            'source_x': source,
            'doi': f"10.1000/sample.{i:06d}",
            'pmcid': f"PMC{i:07d}",
            'pubmed_id': str(30000000 + i),
            'license': random.choice(['cc-by', 'cc-by-nc', 'cc-by-nc-nd']),
            'url': f"https://example.com/paper/{i}"
        })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Add some missing values to make it realistic
    # Randomly set some abstracts to NaN
    missing_abstract_indices = random.sample(range(len(df)), int(0.1 * len(df)))
    df.loc[missing_abstract_indices, 'abstract'] = np.nan
    
    # Randomly set some journals to NaN
    missing_journal_indices = random.sample(range(len(df)), int(0.05 * len(df)))
    df.loc[missing_journal_indices, 'journal'] = np.nan
    
    print(f"Sample dataset generated successfully!")
    print(f"Shape: {df.shape}")
    print(f"Date range: {df['publish_time'].min()} to {df['publish_time'].max()}")
    
    return df

def main():
    """Generate and save sample data"""
    # Generate sample data
    sample_df = generate_sample_data(2000)  # Generate 2000 papers for testing
    
    # Save to CSV
    output_file = 'metadata.csv'
    sample_df.to_csv(output_file, index=False)
    print(f"\nSample data saved to '{output_file}'")
    print("\nYou can now run the analysis scripts with this sample data!")
    print("\nTo run the analysis:")
    print("  python cord19_analysis.py")
    print("\nTo run the Streamlit app:")
    print("  streamlit run streamlit_app.py")

if __name__ == "__main__":
    main()
