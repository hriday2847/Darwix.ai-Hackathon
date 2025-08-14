#!/usr/bin/env python3
"""
Setup script for the Empathetic Code Reviewer
Helps users configure their environment and test the installation
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_gemini_key():
    """Check if Google Gemini API key is configured."""
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key and api_key != "your-gemini-api-key-here":
        print("✅ Google Gemini API key is configured")
        return True
    else:
        print("⚠️  Google Gemini API key not configured")
        print("Please set your Google Gemini API key:")
        print("export GEMINI_API_KEY='your-api-key-here'")
        print("Or create a .env file with:")
        print("GEMINI_API_KEY=your-api-key-here")
        return False

def test_imports():
    """Test if all required modules can be imported."""
    print("🔍 Testing imports...")
    try:
        import google.generativeai
        import fastapi
        import uvicorn
        import pydantic
        import jinja2
        import markdown
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def create_env_file():
    """Create a .env file template."""
    env_content = """# Empathetic Code Reviewer Environment Configuration
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=your-gemini-api-key-here
"""
    
    if not os.path.exists(".env"):
        with open(".env", "w") as f:
            f.write(env_content)
        print("📝 Created .env file template")
        print("Please edit .env and add your Google Gemini API key")
    else:
        print("📝 .env file already exists")

def main():
    """Main setup function."""
    print("🚀 Empathetic Code Reviewer Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Test imports
    if not test_imports():
        return False
    
    # Create .env file
    create_env_file()
    
    # Check API key
    api_key_configured = check_gemini_key()
    
    print("\n" + "=" * 40)
    if api_key_configured:
        print("🎉 Setup completed successfully!")
        print("\nYou can now:")
        print("1. Run the web interface: python api_server.py")
        print("2. Test the example: python test_example.py")
        print("3. Use programmatically: python empathetic_reviewer.py")
    else:
        print("⚠️  Setup completed, but Google Gemini API key needs to be configured")
        print("\nAfter setting your API key, you can:")
        print("1. Run the web interface: python api_server.py")
        print("2. Test the example: python test_example.py")
    
    print("\n📖 For more information, see README.md")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
