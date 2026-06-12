# InsightBot

## Overview

InsightBot is a prototype AI Customer Intelligence Employee designed for ecommerce businesses.

Instead of simply summarizing reviews, InsightBot analyzes customer feedback and converts it into business intelligence. The goal is to help product teams, customer experience teams, and management identify recurring customer issues, business risks, product opportunities, and recommended actions.

The prototype uses customer reviews from ecommerce products, processes them using an LLM, and generates management-focused intelligence reports.

---

## Problem Statement

Most businesses collect large amounts of customer feedback through product reviews.

However, manually reading hundreds of reviews is time-consuming and often leads to missed insights.

InsightBot addresses this problem by acting as an AI Customer Intelligence Employee that continuously monitors customer feedback and reports actionable findings to management.

---

## Approach

### Step 1: Review Collection

Customer reviews were collected from public product pages on Nykaa.

Four skincare products were selected and review data was extracted from product pages using browser automation.

Collected review information included:

* Review title
* Review text
* Rating
* Reviewer information
* Review date

---

### Step 2: Data Extraction

The review data was embedded inside the page HTML.

A custom extraction pipeline was built to:

* Locate review objects inside the HTML
* Parse review information
* Convert reviews into structured JSON files

Each product's reviews were stored separately.

---

### Step 3: Data Aggregation

Review files from multiple products were combined into a single review dataset.

This created a centralized collection of customer feedback for analysis.

---

### Step 4: Customer Intelligence Analysis

The aggregated reviews were sent to a Large Language Model (LLM).

Instead of performing basic sentiment analysis, the model was instructed to act as a Customer Intelligence Employee and generate business-focused insights.

The model analyzed:

* Customer pain points
* Product strengths
* Business risks
* Product opportunities
* Management recommendations

---

### Step 5: Report Generation

The generated intelligence report was automatically saved and displayed through a Streamlit interface.

The report provides management-ready recommendations based on customer feedback.

---

## System Workflow

Product Reviews

↓

Playwright Scraper

↓

HTML Extraction

↓

Structured JSON Files

↓

Review Aggregation

↓

LLM Analysis

↓

Customer Intelligence Report

↓

Management Recommendations

---

## Tools Used

### Data Collection

* Playwright
* Python

### Data Processing

* JSON
* Regex
* Pathlib

### AI Analysis

* Google Gemini 2.5 Flash

### Application Interface

* Streamlit

### Development Environment

* VS Code
* Python Virtual Environment (venv)

---

## Project Structure

```text
InsightBot/

├── agents/
│   └── intelligence_agent.py
│
├── data/
│   ├── raw_reviews/
│   └── processed_reviews/
│
├── outputs/
│   ├── reports/
│   └── screenshots/
│
├── scraper/
│   ├── scraper.py
│   └── extract_reviews.py
│
├── app.py
├── requirements.txt
└── README.md
```

## Prototype Scope

This prototype demonstrates:

* Automated review collection
* Review extraction and structuring
* AI-powered customer intelligence generation
* Management-focused reporting

The prototype analyzed reviews from four skincare products and generated actionable business recommendations.

---

## Future Improvements

* Daily review monitoring
* Competitor review analysis
* Automated alerts for emerging risks
* Trend analysis over time
* ROI estimation for recurring issues
* Dashboard with historical insights
* Multi-platform review collection

---

## Outcome

InsightBot demonstrates how customer reviews can be transformed into business intelligence using AI.

Rather than acting as a review summarizer, the system acts as an AI Customer Intelligence Employee that helps management identify risks, opportunities, and product improvements directly from customer feedback.
