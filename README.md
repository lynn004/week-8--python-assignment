# CORD-19 Data Analysis Project

## Overview
This project provides a comprehensive analysis of the CORD-19 research dataset, which contains information about COVID-19 research papers. The project includes both a Python analysis script and an interactive Streamlit web application for exploring the data.

## Dataset Information
The CORD-19 dataset contains metadata about COVID-19 research papers, including:
- Paper titles and abstracts
- Publication dates
- Authors and journals
- Source information

**Dataset Source:** [Kaggle - CORD-19 Research Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

## Project Structure
```
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── cord19_analysis.py       # Main analysis script
├── streamlit_app.py         # Streamlit web application
├── metadata.csv             # CORD-19 dataset (download separately)
└── analysis_results/        # Generated visualizations and reports
```

## Installation and Setup

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd cord19-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the Dataset
Download the `metadata.csv` file from the [CORD-19 Research Challenge](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) and place it in the project directory.

## Usage

### Option 1: Python Analysis Script
Run the comprehensive analysis script:
```bash
python cord19_analysis.py
```

This script will:
- Load and explore the dataset
- Clean and prepare the data
- Perform various analyses
- Generate visualizations
- Create a summary report

### Option 2: Interactive Streamlit App
Launch the interactive web application:
```bash
streamlit run streamlit_app.py
```

The Streamlit app provides:
- Interactive filters and controls
- Real-time visualizations
- Data exploration tools
- Downloadable filtered datasets

## Features

### Data Analysis
- **Publication Trends**: Analysis of research output over time
- **Journal Analysis**: Top publishing journals and sources
- **Content Analysis**: Title and abstract length distributions
- **Word Frequency**: Most common terms in paper titles
- **COVID-19 Focus**: Identification of COVID-19 related papers

### Visualizations
- Publication trends by year and month
- Top journals and sources
- Distribution of title and abstract lengths
- Word frequency charts
- Interactive word clouds

### Interactive Features (Streamlit App)
- Year range filtering
- Journal selection
- Minimum title length filtering
- Real-time chart updates
- Data export functionality

## Key Findings

Based on the analysis, here are some key insights:

1. **Publication Surge**: Significant increase in COVID-19 related research publications starting in 2020
2. **Top Journals**: Leading medical and scientific journals dominate the publication landscape
3. **Content Patterns**: Average title and abstract lengths vary by journal and publication year
4. **Research Focus**: High concentration of papers with COVID-19, SARS-CoV-2, and coronavirus-related terms

## Technical Details

### Libraries Used
- **pandas**: Data manipulation and analysis
- **matplotlib/seaborn**: Static visualizations
- **plotly**: Interactive visualizations
- **streamlit**: Web application framework
- **wordcloud**: Word cloud generation
- **numpy**: Numerical computations

### Data Processing
- Handling missing values
- Date parsing and manipulation
- Text preprocessing for word analysis
- Statistical calculations and aggregations

## Customization

### Adding New Analyses
To add new analyses, modify the `CORD19Analyzer` class in `cord19_analysis.py`:
```python
def your_new_analysis(self):
    # Your analysis code here
    pass
```

### Modifying the Streamlit App
The Streamlit app is modular and can be easily extended:
- Add new visualization tabs
- Include additional filters
- Modify the layout and styling

## Troubleshooting

### Common Issues

1. **File Not Found Error**
   - Ensure `metadata.csv` is in the project directory
   - Check file permissions

2. **Memory Issues**
   - The full dataset is large; consider using a subset for initial testing
   - Close other applications to free up memory

3. **Missing Dependencies**
   - Run `pip install -r requirements.txt` to install all required packages
   - Ensure Python 3.7+ is installed

## Future Enhancements

Potential improvements for this project:
- Machine learning models for paper classification
- Sentiment analysis of abstracts
- Author collaboration networks
- Topic modeling with LDA
- Integration with external APIs for additional metadata

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Contact

For questions or suggestions, please open an issue on GitHub.

---

**Note**: This project is for educational purposes and demonstrates fundamental data analysis skills using real-world COVID-19 research data.
