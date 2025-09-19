"""
Setup script for CORD-19 Data Analysis Project
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def check_data_file():
    """Check if metadata.csv exists"""
    if os.path.exists('metadata.csv'):
        print("✅ metadata.csv found!")
        return True
    else:
        print("❌ metadata.csv not found!")
        print("You have two options:")
        print("1. Download the real CORD-19 metadata.csv from Kaggle")
        print("2. Generate sample data by running: python setup_sample_data.py")
        return False

def main():
    """Main setup function"""
    print("🔬 CORD-19 Data Analysis Project Setup")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        return
    
    print("\n" + "=" * 50)
    
    # Check for data file
    check_data_file()
    
    print("\n" + "=" * 50)
    print("🚀 Setup complete!")
    print("\nNext steps:")
    print("1. If you don't have metadata.csv, run: python setup_sample_data.py")
    print("2. Run the analysis: python cord19_analysis.py")
    print("3. Launch the Streamlit app: streamlit run streamlit_app.py")

if __name__ == "__main__":
    main()
