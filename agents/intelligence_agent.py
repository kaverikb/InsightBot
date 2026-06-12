import json
import os
from pathlib import Path

import google.generativeai as genai
from dotenv import load_dotenv

# ----------------------------
# Initialize Client
# ----------------------------

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


# ----------------------------
# Load Reviews
# ----------------------------

def load_reviews(data_dir: str = "data/raw_reviews") -> list:
    """
    Load all reviews from JSON files in the specified directory.
    
    Args:
        data_dir: Path to directory containing review JSON files
        
    Returns:
        List of dictionaries with rating, title, and review keys
    """
    all_reviews = []
    
    for file in Path(data_dir).glob("*.json"):
        with open(file, encoding="utf-8") as f:
            reviews = json.load(f)
            
            for review in reviews:
                all_reviews.append(
                    {
                        "rating": review.get("rating"),
                        "title": review.get("title"),
                        "review": review.get("description")
                    }
                )
    
    return all_reviews


# ----------------------------
# Format Reviews
# ----------------------------

def format_reviews(reviews: list) -> str:
    """
    Format reviews into a readable text string.
    
    Args:
        reviews: List of review dictionaries
        
    Returns:
        Formatted reviews as a single string
    """
    reviews_text = ""
    
    for i, review in enumerate(reviews, start=1):
        reviews_text += f"""
Review {i}
Rating: {review['rating']}
Title: {review['title']}
Review: {review['review']}

"""
    
    return reviews_text


# ----------------------------
# Build Prompt
# ----------------------------

def build_prompt(reviews_text: str) -> str:
    """
    Build the prompt for the AI model.
    
    Args:
        reviews_text: Formatted reviews string
        
    Returns:
        Complete prompt for the model
    """
    prompt = f"""
You are InsightBot.

You are not a review summarizer.

You are an AI Customer Intelligence Employee working for an ecommerce company.

Your responsibility is to monitor customer feedback and advise management.

Analyze the reviews below and generate a management report.

Focus on business decisions, product improvements, customer pain points, risks, opportunities, and actions.

Do NOT provide sentiment analysis.

Do NOT provide positive vs negative percentages.

Think like a Product Manager, Customer Experience Manager, and Business Intelligence Analyst.

Return the report in the following format:

# Executive Summary

# Key Customer Pain Points
- recurring problems
- recurring frustrations
- complaint patterns

# Product Strengths
- things customers consistently appreciate

# Business Risks
- issues that could affect ratings, retention, or future sales

# Product Opportunities
- new features
- improvements
- variants
- positioning opportunities

# Recommended Actions
For each action provide:
- Priority (High/Medium/Low)
- Reason
- Expected Business Impact

# Management Brief
Write a short briefing (5-8 lines) that could be directly sent to company leadership.

Reviews:

{reviews_text}
"""
    
    return prompt


# ----------------------------
# Generate Report
# ----------------------------

def generate_report() -> str:
    """
    Generate the customer intelligence report by:
    1. Loading reviews from data directory
    2. Formatting reviews for the prompt
    3. Making API call to generate insights via Gemini
    4. Saving the report to file
    
    Returns:
        Generated report text
    """
    # Load and format reviews
    print("Loading reviews...")
    reviews = load_reviews()
    print(f"Loaded {len(reviews)} reviews\n")
    
    reviews_text = format_reviews(reviews)
    
    # Build prompt
    prompt = build_prompt(reviews_text)
    
    # Generate report
    print("Generating report from Gemini API...")
    response = model.generate_content(prompt)
    report = response.text
    
    # Save report
    Path("outputs/reports").mkdir(
        parents=True,
        exist_ok=True
    )
    
    output_file = Path("outputs/reports") / "customer_intelligence_report.txt"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"Report saved to {output_file}\n")
    
    return report


# ----------------------------
# Main
# ----------------------------

if __name__ == "__main__":
    print("=" * 80)
    print("INSIGHTBOT CUSTOMER INTELLIGENCE REPORT")
    print("=" * 80 + "\n")
    
    report = generate_report()
    
    print(report)