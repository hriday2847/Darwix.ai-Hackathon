import json
import os
from typing import List, Dict, Any
import google.generativeai as genai
from dotenv import load_dotenv
import markdown

load_dotenv()

class EmpatheticCodeReviewer:
    """
    An AI-powered code reviewer that transforms critical feedback into 
    empathetic, constructive guidance using Google Gemini.
    """
    
    def __init__(self, api_key: str = None):
        """Initialize the reviewer with Google Gemini API key."""
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("Google Gemini API key is required. Set GEMINI_API_KEY environment variable or pass it to constructor.")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
    def _analyze_comment_severity(self, comment: str) -> str:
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
    
    def _generate_empathetic_feedback(self, code_snippet: str, comment: str) -> str:
        """Generate empathetic feedback for a single comment using Gemini."""
        
        severity = self._analyze_comment_severity(comment)
        
        # Adjust tone based on severity
        tone_instruction = {
            "harsh": "Be especially gentle and encouraging, acknowledging the effort while providing guidance.",
            "moderate": "Be supportive and educational, focusing on improvement opportunities.",
            "mild": "Be positive and constructive, building on what's already good."
        }[severity]
        
        prompt = f"""
You are an expert senior software developer and a patient, empathetic mentor.
Your mission is to transform blunt, critical code review comments into constructive,
educational, and encouraging feedback. You must help junior developers understand the "why"
behind the feedback, not just the "what".

**Context:**
A developer has submitted the following Python code snippet:
```python
{code_snippet}
```

**The Task:**
Rewrite the following direct and critical review comment into a supportive and educational format.
**Original Comment:** "{comment}"

{tone_instruction}

**Required Output Format:**
You MUST generate a response in Markdown format with the following sections EXACTLY as specified below.

### Analysis of Comment: "{comment}"
* **Positive Rephrasing:** [Start with encouragement. Gently rephrase the core feedback in a positive and supportive tone.]
* **The 'Why':** [Clearly explain the underlying software principle (e.g., performance, readability, Pythonic conventions like PEP 8). Explain why the suggested change is better.]
* **Suggested Improvement:** [Provide a concrete code example in a Python code block demonstrating the recommended fix.]
* **Further Reading:** [highly encouraged: Provide a relevant link to external documentation, a style guide (like a specific PEP 8 rule), or an article that explains the concept further.]

Maintain a consistently encouraging and mentor-like tone throughout.
"""

        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return f"""### Analysis of Comment: "{comment}"

* **Positive Rephrasing:** I understand the feedback about this code. Let me help you improve it!
* **The 'Why':** This comment suggests there's room for improvement in the code structure or approach.
* **Suggested Improvement:** 
```python
# Improvement suggestion would go here
```
* **Further Reading:** Check out Python best practices documentation for more guidance."""
    
    def review_code(self, code_snippet: str, review_comments: List[str]) -> str:
        """
        Process code and review comments to generate empathetic feedback.
        
        Args:
            code_snippet: The code being reviewed
            review_comments: List of critical review comments
            
        Returns:
            Formatted markdown report with empathetic feedback
        """
        
        markdown_report = []
        
        # Header
        markdown_report.append("# Empathetic Code Review Report")
        markdown_report.append("")
        markdown_report.append("*Transforming feedback into growth opportunities*")
        markdown_report.append("")
        
        # Code snippet section
        markdown_report.append("## Code Under Review")
        markdown_report.append("")
        markdown_report.append(f"```python\n{code_snippet}\n```")
        markdown_report.append("")
        
        # Process each comment
        for i, comment in enumerate(review_comments, 1):
            markdown_report.append(f"---")
            markdown_report.append(f"## Analysis {i}: \"{comment}\"")
            markdown_report.append("")
            
            feedback = self._generate_empathetic_feedback(code_snippet, comment)
            markdown_report.append(feedback)
            markdown_report.append("")
        
        # Holistic summary
        markdown_report.append("---")
        markdown_report.append("## Overall Summary")
        markdown_report.append("")
        markdown_report.append(self._generate_holistic_summary(code_snippet, review_comments))
        markdown_report.append("")
        markdown_report.append("*Remember: Every piece of feedback is an opportunity to grow. You're building great software!*")
        
        return "\n".join(markdown_report)
    
    def _generate_holistic_summary(self, code_snippet: str, review_comments: List[str]) -> str:
        """Generate an encouraging overall summary of the feedback using Gemini."""
        
        prompt = f"""
You are an encouraging mentor. Based on this code and the review comments, provide a brief, 
positive summary that:
1. Acknowledges the developer's effort
2. Highlights the key areas for improvement
3. Ends with encouragement and motivation

Code: {code_snippet}
Comments: {review_comments}

Keep it under 3 sentences and make it encouraging.
"""

        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
            
        except Exception as e:
            return "Great work on this code! The feedback highlights some areas where we can make improvements for better performance and readability. Keep up the excellent work and remember that every review is a learning opportunity!"


def main():
    """Example usage of the EmpatheticCodeReviewer."""
    
    # Example input from the hackathon specification
    example_input = {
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
    
    try:
        reviewer = EmpatheticCodeReviewer()
        report = reviewer.review_code(
            example_input["code_snippet"], 
            example_input["review_comments"]
        )
        
        # Save the report
        with open("empathetic_review_report.md", "w", encoding="utf-8") as f:
            f.write(report)
        
        print("✅ Empathetic code review report generated successfully!")
        print("📄 Report saved as 'empathetic_review_report.md'")
        print("\n" + "="*50)
        print(report)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure you have set your GEMINI_API_KEY environment variable.")

if __name__ == "__main__":
    main()
