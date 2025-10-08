#!/usr/bin/env python3
"""
Smart Weather Application Startup Script
This script handles the initialization and startup of the Smart Weather application.
"""

import os
import sys
import subprocess
import time

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False

def check_wkhtmltopdf():
    """Check if wkhtmltopdf is installed for PDF generation"""
    try:
        subprocess.run(["wkhtmltopdf", "--version"], capture_output=True, check=True)
        print("✅ wkhtmltopdf is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("⚠️  wkhtmltopdf not found - PDF export will not work")
        print("   Download from: https://wkhtmltopdf.org/downloads.html")
        return False

def setup_config():
    """Setup configuration file"""
    config_path = "config.py"
    if os.path.exists(config_path):
        print("✅ Configuration file exists")
        return True
    
    print("⚠️  Please update your API key in config.py")
    print("   Get a free API key from: https://openweathermap.org/api")
    return True

def start_application():
    """Start the Flask application"""
    print("\n🚀 Starting Smart Weather Application...")
    print("📍 Application will be available at: http://localhost:5000")
    print("👤 Login credentials: admin / 123")
    print("\n" + "="*50)
    
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")

def main():
    """Main startup function"""
    print("🌤️  Smart Weather Application Setup")
    print("="*40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("❌ Setup failed. Please install requirements manually.")
        sys.exit(1)
    
    # Check optional dependencies
    check_wkhtmltopdf()
    
    # Setup configuration
    setup_config()
    
    print("\n✅ Setup completed successfully!")
    print("⏳ Starting application in 3 seconds...")
    time.sleep(3)
    
    # Start the application
    start_application()

if __name__ == "__main__":
    main()