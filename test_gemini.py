#!/usr/bin/env python3
"""
Simple test script to debug Gemini API integration
"""

import os
import google.generativeai as genai

def test_gemini_api():
    """Test the Gemini API with a simple prompt."""
    
    # Set up the API key
    api_key = "AIzaSyDz1ad4o_kzzDJCQG3mZid4J15RuLQImK8"
    genai.configure(api_key=api_key)
    
    try:
        print("🤖 Testing Gemini API...")
        print("=" * 50)
        
        # List available models
        print("📋 Available models:")
        for m in genai.list_models():
            print(f"  - {m.name}")
        print("=" * 50)
        
        # Try different model names
        model_names = ['gemini-1.5-pro', 'gemini-1.5-flash', 'gemini-pro', 'gemini-1.0-pro']
        
        for model_name in model_names:
            try:
                print(f"🔄 Trying model: {model_name}")
                model = genai.GenerativeModel(model_name)
                
                # Simple test prompt
                test_prompt = "Hello! Can you help me with a simple Python question?"
                
                response = model.generate_content(test_prompt)
                print(f"✅ Success with {model_name}!")
                print(f"Response: {response.text[:100]}...")
                print("=" * 50)
                
                # If successful, use this model for the full test
                return test_full_prompt(model, model_name)
                
            except Exception as e:
                print(f"❌ Failed with {model_name}: {e}")
                continue
        
        print("❌ No working model found")
        return False
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"Error type: {type(e)}")
        return False

def test_full_prompt(model, model_name):
    """Test the full empathetic code review prompt."""
    
    test_prompt = """
You are an expert senior software developer and a patient, empathetic mentor.
Your mission is to transform blunt, critical code review comments into constructive,
educational, and encouraging feedback.

**Context:**
A developer has submitted the following Python code snippet:
```python
def get_active_users(users):
    results = []
    for u in users:
        if u.is_active == True and u.profile_complete == True:
            results.append(u)
    return results
```

**The Task:**
Rewrite the following direct and critical review comment into a supportive and educational format.
**Original Comment:** "This is inefficient. Don't loop twice conceptually."

**Required Output Format:**
You MUST generate a response in Markdown format with the following sections EXACTLY as specified below.

### Analysis of Comment: "This is inefficient. Don't loop twice conceptually."
* **Positive Rephrasing:** [Start with encouragement. Gently rephrase the core feedback in a positive and supportive tone.]
* **The 'Why':** [Clearly explain the underlying software principle (e.g., performance, readability, Pythonic conventions like PEP 8). Explain why the suggested change is better.]
* **Suggested Improvement:** [Provide a concrete code example in a Python code block demonstrating the recommended fix.]
* **Further Reading:** [highly encouraged: Provide a relevant link to external documentation, a style guide (like a specific PEP 8 rule), or an article that explains the concept further.]

Maintain a consistently encouraging and mentor-like tone throughout.
"""
    
    try:
        print(f"🧪 Testing full prompt with {model_name}...")
        response = model.generate_content(test_prompt)
        
        print("✅ Full prompt successful!")
        print("📄 Response:")
        print("=" * 50)
        print(response.text)
        print("=" * 50)
        
        return True
        
    except Exception as e:
        print(f"❌ Error with full prompt: {e}")
        return False

if __name__ == "__main__":
    test_gemini_api()
