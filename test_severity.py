#!/usr/bin/env python3
"""
Simple test script to demonstrate severity analysis functionality
"""

def analyze_comment_severity(comment: str) -> str:
    """Analyze the severity of a comment to adjust tone accordingly."""
    harsh_words = ["terrible", "awful", "horrible", "useless", "wrong", "bad", "stupid", "idiot"]
    moderate_words = ["inefficient", "slow", "poor", "not good", "shouldn't", "don't"]
    
    comment_lower = comment.lower()
    
    if any(word in comment_lower for word in harsh_words):
        return "harsh"
    elif any(word in comment_lower for word in moderate_words):
        return "moderate"
    else:
        return "mild"

def main():
    """Test the severity analysis functionality."""
    
    print("🔍 Testing Severity Analysis")
    print("=" * 40)
    
    test_comments = [
        "This is terrible code!",
        "This is inefficient.",
        "Consider using a better approach.",
        "Don't do this.",
        "This is wrong.",
        "Great work, but could be improved."
    ]
    
    for comment in test_comments:
        severity = analyze_comment_severity(comment)
        print(f"Comment: '{comment}' -> Severity: {severity}")
    
    print("\n" + "=" * 40)
    print("✅ Severity analysis test completed!")
    print("\nThis shows how the system adjusts tone based on comment harshness:")
    print("- Harsh comments → Extra gentle and encouraging responses")
    print("- Moderate comments → Supportive and educational responses") 
    print("- Mild comments → Positive and constructive responses")

if __name__ == "__main__":
    main()
