#!/usr/bin/env python3
"""
Smart Weather System Setup Script
"""

import subprocess
import sys
import os

def install_requirements():
    """Install Python requirements"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Python requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False

def check_wkhtmltopdf():
    """Check if wkhtmltopdf is installed"""
    try:
        subprocess.check_call(["wkhtmltopdf", "--version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ wkhtmltopdf is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  wkhtmltopdf not found. PDF export may not work.")
        print("   Download from: https://wkhtmltopdf.org/downloads.html")
        return False

def main():
    print("🌤️  Smart Weather System Setup")
    print("=" * 40)
    
    # Install Python requirements
    if not install_requirements():
        sys.exit(1)
    
    # Check wkhtmltopdf
    check_wkhtmltopdf()
    
    print("\n🚀 Setup complete! Run the application with:")
    print("   python app.py")

if __name__ == "__main__":
    main()