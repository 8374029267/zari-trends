import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
print("======================================================================================")
print("                    ZARI TRENDS - INTEGRATED ANALYTICS            ")
print("====================================================================================\n")
# (NumPy) ---
sales = np.array([16,14,16,19,14,14,19,17,13,16,13,13,15,10,85,120,95,14,12,13,19,13,14,12,17,18,11,13,13,13])
avg_sales=22.83
max_sales=120
lead_time=3

safety_stock=(max_sales - avg_sales) * lead_time
reorder_point = (avg_sales * lead_time) + safety_stock

print(f"1. Average Daily Sales: {avg_sales} units")
print(f"2. Safety Stock Needed: {round(safety_stock, 1)} units")
print(f"3. Reorder Point Trigger:{round(reorder_point , 1)} units\n")

print("---Processing Sales Channel Data (pandas) ---")

data = {
    'Order_ID': [101,102,103,104,105,106,107,108],
    'Channel': ['Instagram','Tiktok', 'Website','Instagram','Tiktok','Instagram','Website','Tiktok'],
    'Amount_Spent': [1200,4500,1500,3200,5100,1100,2400,4800],
    'Payment_Method': ['UPI','Credit Card','UPI','UPI','Credit Card','Cash','NetBanking','UPI']
    
}
df=pd.DataFrame(data)
channel_revenue = df.groupby('Channel')['Amount_Spent'].sum()

print("\nTotal Revenue by Marketing Channel:")
print(channel_revenue)

popular_payment= df['Payment_Method'].value_counts().idxmax()
print(f"\nMost Popular Payment Method: {popular_payment}")
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.plot(range(1,31),sales,marker='o', color='purple',label='Daily Saled')
plt.axhline(y=reorder_point,color='red', linestyle='--',label='Reorder Level')
plt.title('30-Day Inventary & Spikes')
plt.xlabel('Day')
plt.ylabel('Units')
plt.legend()
plt.grid(True)


plt.subplot(1,2,2)
channel_revenue.plot(kind='bar',color=['pink','black','purple'])
plt.title('Revenue by Marketing Channel')
plt.ylabel('Total Revenue (RS)')
plt.xticks(rotation=0)

plt.tight_layout()
print("\nRendering project dashboard window...")
plt.show()