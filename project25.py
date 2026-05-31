import pandas as pd

# 1. 讀取資料 (データの読み込み)
df = pd.read_csv("Grocery_Inventory_and_Sales_Dataset.csv")

# 2. 資料前處理: 將單價 (Unit_Price) 的字串（如含 $ 符號）轉換為浮點數
if df['Unit_Price'].dtype == 'object':
    df['Unit_Price'] = df['Unit_Price'].replace('[\$,]', '', regex=True).astype(float)

# (1) 計算每個商品的總庫存價值
# 庫存數量 (Stock_Quantity) × 單價 (Unit_Price)
df['Total_Inventory_Value'] = df['Stock_Quantity'] * df['Unit_Price']

print("=== (1) 每個商品的總庫存價值 (僅顯示前5筆) ===")
print(df[['Product_Name', 'Total_Inventory_Value']].head())
print("\n")


# (2) 找出最暢銷商品
# 取得銷售量 (Sales_Volume) 最大的資料行
best_seller = df.loc[df['Sales_Volume'].idxmax()]

print("=== (2) 最暢銷商品 ===")
print(f"商品名稱: {best_seller['Product_Name']}")
print(f"銷售量: {best_seller['Sales_Volume']}")
print("\n")


# (3) 計算9折後的收入
# 每個商品的折扣後收入 = 銷售量 (Sales_Volume) × 單價 (Unit_Price) × 0.9
df['Discounted_Revenue'] = df['Sales_Volume'] * df['Unit_Price'] * 0.9
total_discounted_revenue = df['Discounted_Revenue'].sum()

print("=== (3) 9折後的收入 ===")
print(f"所有商品9折後的總收入: ${total_discounted_revenue:,.2f}")