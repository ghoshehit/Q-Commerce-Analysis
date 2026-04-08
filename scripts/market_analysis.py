import pandas as pd

# Load the 1M+ record cleaned dataset
file_path = 'data/quick_commerce_data_modified_cleaned.csv'
df = pd.read_csv(file_path)

# 1. Market Share Analysis (Who has the most orders in this dataset?)
market_share = df['Company'].value_counts(normalize=True) * 100

# 2. Speed Performance (Average Delivery Time per Brand)
delivery_speed = df.groupby('Company')['Delivery_Time_Min'].mean().sort_values()

# 3. High-Value Orders (Which brand is selling more expensive carts?)
avg_order_value = df.groupby('Company')['Order_Value'].mean().sort_values(ascending=False)

print("📊 --- MARKET SHARE (%) ---")
print(market_share)

print("\n⏱️ --- AVG DELIVERY TIME (MINS) ---")
print(delivery_speed)

print("\n💰 --- AVG ORDER VALUE (INR) ---")
print(avg_order_value)