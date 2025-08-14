#!/usr/bin/env python3
"""
Test script for the Empathetic Code Reviewer
Demonstrates the exact example from the Darwix AI Hackathon Mission 1
"""

import json
import os
from empathetic_reviewer import EmpatheticCodeReviewer

def test_hackathon_example():
    """Test the exact example provided in the hackathon specification."""
    
    # The exact input from the hackathon specification
    test_input = {
        "code_snippet": """def get_active_users(users):
    results = []
    for u in users:
        if u.is_active == True and u.profile_complete == True:
            results.append(u)
    return results""",
        "review_comments": [
            "This is inefficient. Don't loop twice conceptually.",
            "Variable 'u' is a bad name.",
            "Boolean comparison '== True' is redundant."
        ]
    }
    
    print("🧪 Testing Empathetic Code Reviewer")
    print("=" * 50)
    print(f"Code Snippet:\n{test_input['code_snippet']}")
    print(f"\nCritical Comments: {test_input['review_comments']}")
    print("=" * 50)
    
    try:
        # Check if API key is available
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("❌ Error: GEMINI_API_KEY environment variable not set")
            print("Please set your Google Gemini API key:")
            print("export GEMINI_API_KEY='your-api-key-here'")
            return False
        
        # Initialize the reviewer
        print("🤖 Initializing Empathetic Code Reviewer...")
        reviewer = EmpatheticCodeReviewer(api_key)
        
        # Generate empathetic review
        print("💭 Generating empathetic feedback...")
        report = reviewer.review_code(
            test_input["code_snippet"], 
            test_input["review_comments"]
        )
        
        # Save the report
        output_file = "hackathon_example_report.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(report)
        
        print(f"✅ Success! Report saved to '{output_file}'")
        print("\n" + "=" * 50)
        print("📄 GENERATED REPORT:")
        print("=" * 50)
        print(report)
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_severity_analysis():
    """Test the severity analysis functionality."""
    
    print("\n🔍 Testing Severity Analysis")
    print("=" * 30)
    
    try:
        reviewer = EmpatheticCodeReviewer("dummy-key")  # We won't make API calls
        
        test_comments = [
            "This is terrible code!",
            "This is inefficient.",
            "Consider using a better approach."
        ]
        
        for comment in test_comments:
            severity = reviewer._analyze_comment_severity(comment)
            print(f"Comment: '{comment}' -> Severity: {severity}")
            
    except Exception as e:
        print(f"❌ Error in severity analysis: {e}")

if __name__ == "__main__":
    print("🚀 Empathetic Code Reviewer - Hackathon Test")
    print("=" * 50)
    
    # Test severity analysis (doesn't require API key)
    test_severity_analysis()
    
    # Test full functionality (requires API key)
    success = test_hackathon_example()
    
    if success:
        print("\n🎉 All tests completed successfully!")
        print("📖 Check 'hackathon_example_report.md' for the full report")
    else:
        print("\n⚠️  Some tests failed. Check the error messages above.")
    
    print("\n💡 To run the web interface:")
    print("   python api_server.py")
    print("   Then open http://localhost:8000 in your browser")
