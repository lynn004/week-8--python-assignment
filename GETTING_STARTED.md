# Getting Started with CORD-19 Data Analysis

## Quick Start Guide

This guide will help you get up and running with the CORD-19 data analysis project in just a few steps.

## Option 1: Quick Demo (No Dataset Required)

If you want to see how the analysis works without downloading the full dataset:

```bash
# Run the demo
python demo.py
```

This will create a small sample dataset and show you the basic analysis capabilities.

## Option 2: Full Analysis (Requires Dataset)

### Step 1: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Or run the setup script
python setup.py
```

### Step 2: Get the Dataset

You have two options:

#### Option A: Download Real Data (Recommended)
1. Go to [Kaggle CORD-19 Dataset](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
2. Download the `metadata.csv` file
3. Place it in your project directory

#### Option B: Generate Sample Data
```bash
# Generate sample data for testing
python setup_sample_data.py
```

### Step 3: Run the Analysis

```bash
# Run comprehensive analysis
python cord19_analysis.py
```

### Step 4: Launch Interactive App

```bash
# Start the Streamlit web application
streamlit run streamlit_app.py
```

## Project Structure

```
cord19-analysis/
├── README.md                 # Main documentation
├── GETTING_STARTED.md        # This file
├── requirements.txt          # Python dependencies
├── setup.py                  # Setup script
├── demo.py                   # Demo without dataset
├── setup_sample_data.py      # Generate sample data
├── cord19_analysis.py       # Main analysis script
├── streamlit_app.py         # Interactive web app
├── CORD19_Analysis.ipynb    # Jupyter notebook
└── metadata.csv             # Dataset (download separately)
```

## What You'll Learn

### Data Analysis Skills
- Loading and exploring large datasets
- Handling missing data
- Data cleaning and preprocessing
- Statistical analysis
- Time series analysis

### Visualization Skills
- Creating meaningful charts
- Publication trends over time
- Distribution analysis
- Word frequency analysis
- Interactive visualizations

### Python Skills
- Pandas for data manipulation
- Matplotlib/Seaborn for plotting
- Streamlit for web applications
- Object-oriented programming
- Data analysis workflows

## Expected Results

After running the analysis, you should see:

1. **Publication Trends**: Charts showing research output over time
2. **Journal Analysis**: Top publishing journals and sources
3. **Content Analysis**: Title/abstract length distributions
4. **Word Analysis**: Most frequent terms in paper titles
5. **COVID-19 Focus**: Percentage of COVID-19 related papers

## Troubleshooting

### Common Issues

**"metadata.csv not found"**
- Make sure you've downloaded the file from Kaggle
- Check that it's in the same directory as the scripts
- Or run `python setup_sample_data.py` to generate sample data

**"Module not found" errors**
- Run `pip install -r requirements.txt`
- Make sure you're using Python 3.7+

**Memory issues**
- The full dataset is large (~500MB+)
- Close other applications
- Consider using the sample data generator

**Streamlit app won't start**
- Make sure Streamlit is installed: `pip install streamlit`
- Try: `streamlit run streamlit_app.py --server.port 8501`

### Getting Help

1. Check the error messages carefully
2. Ensure all dependencies are installed
3. Try running the demo first: `python demo.py`
4. Check the README.md for detailed documentation

## Next Steps

Once you have the basic analysis working:

1. **Explore the Streamlit App**: Use the interactive filters to explore different aspects of the data
2. **Modify the Analysis**: Add your own analysis functions to `cord19_analysis.py`
3. **Customize Visualizations**: Create new charts and plots
4. **Extend the App**: Add new features to the Streamlit application
5. **Share Your Findings**: Export results and create reports

## Learning Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Tutorials](https://matplotlib.org/stable/tutorials/index.html)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Data Analysis with Python](https://www.coursera.org/learn/data-analysis-with-python)

## Success Criteria

You'll know you're successful when you can:
- ✅ Load and explore the CORD-19 dataset
- ✅ Clean and prepare the data for analysis
- ✅ Create meaningful visualizations
- ✅ Identify key trends and patterns
- ✅ Use the interactive Streamlit app
- ✅ Generate insights from the data

Happy analyzing! 🔬📊
