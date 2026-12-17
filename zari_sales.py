import numpy as np

print("---Zari Trends Data Simulation----")
np.random.seed(42)
sales = np.random.normal(15,3,30).astype(int)

sales[14] = 85
sales[15] = 120
sales[16] = 95

print("\nMonthly Sales Array:")
print(sales)

print("\nHighest Daily Sales:",np.max(sales))
print("Average Daily Sales:",round(np.mean(sales),2))
print("Sales Volatility:",round(np.std(sales),2))
print("n------------Daay2: Inventory Optimization------------")
lead_time = 3 
avg_sales = np.mean(sales)
max_sales = np.max(sales)

safety_stock = (max_sales - avg_sales) * lead_time 
recoder_point=(avg_sales * lead_time ) + safety_stock

print("Safety Stock Needed:",round(safety_stock,2),"units")
print("Recoder Point Trigger:",round(recoder_point,2),"units")

current_stock=250
print(f"\Current Stock in Warehouse: {current_stock} units")
if current_stock <= recoder_point:
    print("ALERT : Stock is critically low! Place a reorder immediately!")
else:
    print("Status:Stock levels are safe.")


import matplotlib.pyplot as plt
print("\n-------------Day 3 : Generating Visual Dashboard--------------")
plt.figure(figsize=(10,5))
plt.plot(range(1,31),sales,marker='o',color='purple',label='Daily Sales')

plt.axhline(y=max_sales,color='red',linestyle='--',label='Peak Sales Trigger')
plt.axhline(y=np.mean(sales),color='orange',linestyle=':',label='Average Sales')

plt.title('Zari Trends - 30 Day Sales & Spike Analysis')
plt.xlabel('Day of Month')
plt.ylabel('Units Sold')
plt.legend()
plt.grid(True)

print("Displaying dasboard window......")
plt.show()