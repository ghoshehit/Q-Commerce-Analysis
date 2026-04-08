import pandas as pd
import sqlite3

# --- STEP 1: LOAD DATA & CREATE DATABASE ---
# Load the 1M+ record cleaned dataset
# Ensure this filename matches exactly what is in your 'data' folder
file_path = 'data/quick_commerce_data_modified_cleaned.csv'
df = pd.read_csv(file_path)

# Connect to (or create) the SQL database
conn = sqlite3.connect('data/qcommerce_market.db')

# Upload the data to a table named 'market_data'
# 'if_exists=replace' ensures the table is fresh every time you run the script
df.to_sql('market_data', conn, if_exists='replace', index=False)
print("✅ SUCCESS: CSV data migrated to 'market_data' table.")


# --- STEP 2: RUN BUSINESS INTELLIGENCE QUERIES ---

# Query 1: Analyzing Customer Loyalty
# Identifying brands that keep customers happy (Rating > 4.5) even with delays (>30 min)
query_loyalty = """
SELECT Company, COUNT(*) as Loyal_Customers
FROM market_data
WHERE Delivery_Time_Min > 30 AND Customer_Rating > 4.5
GROUP BY Company
ORDER BY Loyal_Customers DESC;
"""

# Query 2: Premium Category Revenue
# Identifying which brand dominates high-value item sales
query_premium = """
SELECT Company, SUM(Order_Value) as Total_Revenue
FROM market_data
WHERE Product_Category IN ('Electronics', 'Home Decor')
GROUP BY Company
ORDER BY Total_Revenue DESC;
"""

print("\n📊 --- BRAND LOYALTY LEADERBOARD ---")
print(pd.read_sql_query(query_loyalty, conn))

print("\n💎 --- PREMIUM CATEGORY REVENUE LEADERS ---")
print(pd.read_sql_query(query_premium, conn))

# Close the connection
conn.close()