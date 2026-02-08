import pandas as pd
import matplotlib.pyplot as plt

# Data for 2025
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", 
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# get revenue and labor costs from the recently edited CSV files
revenue_df = pd.read_csv('/home/clayc/projects/test_data/trend_analysis/monthly_revenue_2025.csv')
labor_costs_df = pd.read_csv('/home/clayc/projects/test_data/trend_analysis/monthly_labor_costs_2025.csv')

revenue = revenue_df['Revenue_USD'].tolist()
labor_costs = labor_costs_df['Labor_Cost_USD'].tolist()

# Create DataFrame
df = pd.DataFrame({
    'Month': months,
    'Revenue': revenue,
    'Labor_Cost': labor_costs
})

# Calculate Profit
df['Profit'] = df['Revenue'] - df['Labor_Cost']

# Plotting the trends
plt.figure(figsize=(10, 6))
plt.plot(df['Month'], df['Revenue'], marker='o', label='Monthly Revenue', color='green', linewidth=2)
plt.plot(df['Month'], df['Labor_Cost'], marker='s', label='Labor Costs', color='red', linewidth=2)

# Highlight the intersection/break-even point
plt.title('2025 Financial Trend: Small Business Revenue vs. Labor Costs')
plt.xlabel('Month')
plt.ylabel('USD ($)')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

plt.tight_layout()
plt.show()