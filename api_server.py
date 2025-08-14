from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from typing import List
import uvicorn
from empathetic_reviewer import EmpatheticCodeReviewer
import os

app = FastAPI(
    title="Empathetic Code Reviewer API",
    description="Transform critical code review feedback into constructive, educational guidance using Google Gemini",
    version="1.0.0"
)

class CodeReviewRequest(BaseModel):
    code_snippet: str
    review_comments: List[str]

class CodeReviewResponse(BaseModel):
    markdown_report: str
    message: str

@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve a simple HTML interface for the empathetic code reviewer."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Empathetic Code Reviewer</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                background: white;
                border-radius: 15px;
                padding: 30px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
                font-size: 2.5em;
            }
            .subtitle {
                text-align: center;
                color: #666;
                font-style: italic;
                margin-bottom: 40px;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 8px;
                font-weight: bold;
                color: #333;
            }
            textarea {
                width: 100%;
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-family: 'Courier New', monospace;
                font-size: 14px;
                resize: vertical;
                min-height: 120px;
            }
            .comments-section {
                margin-top: 20px;
            }
            .comment-input {
                margin-bottom: 10px;
            }
            .comment-input input {
                width: calc(100% - 100px);
                padding: 8px 12px;
                border: 2px solid #ddd;
                border-radius: 6px;
                margin-right: 10px;
            }
            button {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                padding: 12px 24px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 16px;
                font-weight: bold;
                transition: transform 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
            }
            .add-comment-btn {
                background: #28a745;
                padding: 8px 16px;
                font-size: 14px;
            }
            .remove-comment-btn {
                background: #dc3545;
                padding: 8px 16px;
                font-size: 14px;
            }
            .result {
                margin-top: 30px;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 8px;
                border-left: 4px solid #667eea;
                white-space: pre-wrap;
                font-family: 'Courier New', monospace;
                max-height: 600px;
                overflow-y: auto;
            }
            .loading {
                text-align: center;
                color: #666;
                font-style: italic;
            }
            .error {
                color: #dc3545;
                background: #f8d7da;
                padding: 10px;
                border-radius: 5px;
                margin-top: 10px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤝 Empathetic Code Reviewer</h1>
            <p class="subtitle">Transforming Critical Feedback into Constructive Growth</p>
            
            <form id="reviewForm">
                <div class="form-group">
                    <label for="codeSnippet">Code Snippet:</label>
                    <textarea id="codeSnippet" placeholder="Paste your code here..." required>def get_active_users(users):
    results = []
    for u in users:
        if u.is_active == True and u.profile_complete == True:
            results.append(u)
    return results</textarea>
                </div>
                
                <div class="form-group">
                    <label>Review Comments:</label>
                    <div id="commentsContainer">
                        <div class="comment-input">
                            <input type="text" class="comment" placeholder="Enter a review comment..." required>
                            <button type="button" class="remove-comment-btn" onclick="removeComment(this)">Remove</button>
                        </div>
                    </div>
                    <button type="button" class="add-comment-btn" onclick="addComment()">+ Add Comment</button>
                </div>
                
                <button type="submit">Generate Empathetic Review</button>
            </form>
            
            <div id="result"></div>
        </div>

        <script>
            function addComment() {
                const container = document.getElementById('commentsContainer');
                const div = document.createElement('div');
                div.className = 'comment-input';
                div.innerHTML = `
                    <input type="text" class="comment" placeholder="Enter a review comment..." required>
                    <button type="button" class="remove-comment-btn" onclick="removeComment(this)">Remove</button>
                `;
                container.appendChild(div);
            }
            
            function removeComment(button) {
                const container = document.getElementById('commentsContainer');
                if (container.children.length > 1) {
                    button.parentElement.remove();
                }
            }
            
            document.getElementById('reviewForm').addEventListener('submit', async (e) => {
                e.preventDefault();
                
                const resultDiv = document.getElementById('result');
                resultDiv.innerHTML = '<div class="loading">Generating empathetic review...</div>';
                
                const codeSnippet = document.getElementById('codeSnippet').value;
                const comments = Array.from(document.querySelectorAll('.comment')).map(input => input.value).filter(c => c.trim());
                
                try {
                    const response = await fetch('/review', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify({
                            code_snippet: codeSnippet,
                            review_comments: comments
                        })
                    });
                    
                    const data = await response.json();
                    
                    if (response.ok) {
                        resultDiv.innerHTML = `<div class="result">${data.markdown_report}</div>`;
                    } else {
                        resultDiv.innerHTML = `<div class="error">Error: ${data.detail}</div>`;
                    }
                } catch (error) {
                    resultDiv.innerHTML = `<div class="error">Error: ${error.message}</div>`;
                }
            });
            
            // Add initial comments
            addComment();
            addComment();
            addComment();
            
            // Set example comments
            setTimeout(() => {
                const comments = document.querySelectorAll('.comment');
                if (comments.length >= 3) {
                    comments[0].value = "This is inefficient. Don't loop twice conceptually.";
                    comments[1].value = "Variable 'u' is a bad name.";
                    comments[2].value = "Boolean comparison '== True' is redundant.";
                }
            }, 100);
        </script>
    </body>
    </html>
    """
    return html_content

@app.post("/review", response_model=CodeReviewResponse)
async def review_code(request: CodeReviewRequest):
    """
    Generate empathetic code review feedback using Google Gemini.
    
    Takes a code snippet and list of critical review comments,
    returns a markdown report with empathetic, constructive feedback.
    """
    try:
        # Check if API key is available
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise HTTPException(
                status_code=500, 
                detail="Google Gemini API key not configured. Please set GEMINI_API_KEY environment variable."
            )
        
        # Initialize the empathetic reviewer
        reviewer = EmpatheticCodeReviewer(api_key)
        
        # Generate the empathetic review
        markdown_report = reviewer.review_code(
            request.code_snippet, 
            request.review_comments
        )
        
        return CodeReviewResponse(
            markdown_report=markdown_report,
            message="Empathetic review generated successfully using Google Gemini!"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "Empathetic Code Reviewer (Google Gemini)"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
