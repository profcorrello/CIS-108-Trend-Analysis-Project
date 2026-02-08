# Trend Analysis

A Python project for analyzing financial trends in small business data, specifically examining the relationship between revenue and labor costs over time.

## Purpose

This project performs trend analysis on monthly financial data to:
- Calculate profit margins by comparing revenue against labor costs
- Visualize financial trends over time
- Identify critical business metrics and break-even points
- Support educational demonstrations of predictive analytics

## Operations

### Data Processing
- Reads monthly revenue data from `montly_revenue_2025.csv`
- Reads monthly labor cost data from `monthly_labor_costs_2025.csv`
- Calculates monthly profit (Revenue - Labor Costs)
- Processes 2025 fiscal year data across all 12 months

### Visualization
- Generates line plots showing revenue vs. labor cost trends
- Highlights key financial metrics and intersection points
- Creates visual representations suitable for business analysis

### Key Features
- **Revenue Tracking**: Monthly revenue analysis for trend identification
- **Cost Analysis**: Labor cost monitoring and trend detection
- **Profit Calculation**: Automated profit margin computation
- **Visual Analytics**: Comprehensive chart generation for financial insights

## Files Structure
```
├── main.py                 # Entry point with basic greeting
├── test_run.py             # Main analysis script with data processing and visualization
├── montly_revenue_2025.csv # Monthly revenue data for 2025
├── monthly_labor_costs_2025.csv # Monthly labor cost data for 2025
├── instructions.md         # Educational context and exercise setup
└── README.md              # This file
```

## Usage

Run the main analysis:
```bash
python test_run.py
```

This will:
1. Load the CSV data files
2. Process the financial data
3. Calculate profit margins
4. Generate and display trend visualization

## Dependencies
- pandas: Data manipulation and analysis
- matplotlib: Data visualization and plotting

## Educational Context

This project was designed as a practical exercise for "Intro to AI" students, demonstrating how AI and data analysis can be applied to real-world business scenarios. The analysis helps identify:
- When a business may become unprofitable
- Trends in cost vs. revenue relationships
- Critical decision points for business strategy