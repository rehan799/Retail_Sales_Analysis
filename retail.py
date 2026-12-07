import pandas as pd;
import numpy as np;
import matplotlib.pyplot as plt;

#Load files
sdf = pd.read_csv('bm_sales.csv');
pdf = pd.read_csv('bm_skus.csv');
stdf = pd.read_csv('bm_stores.csv');


#########################################################
#Inspect,clean and merge the dataframes

#Data Inspection

#Sales
print(sdf.head());
print(sdf.columns);
print(sdf.shape);
print(sdf.info());
print(sdf.describe());

#products
print(pdf.head());
print(pdf.columns);
print(pdf.shape);
print(pdf.info());
print(pdf.describe());

#stores
print(stdf.head());
print(stdf.columns);
print(stdf.shape);
print(stdf.info());
print(stdf.describe());


#Data Quality Assessment

#Sales
print(sdf.isnull().sum());
print(sdf.duplicated().sum);


#Products
print(pdf.isnull().sum());
print(pdf.duplicated().sum());

#Stores
print(stdf.isnull().sum());
print(stdf.duplicated().sum());


print(sdf[sdf.duplicated(keep=False)]['customer_id'].isnull().sum());

#Referential Integrity check

print(sdf['store_id'].isin(stdf['store_id']).all());
print(sdf['sku_id'].isin(pdf['sku_id']).all());


#Data Cleaning

#Change date to datetime format
sdf['date']=pd.to_datetime(sdf['date']);
stdf['opening_date']=pd.to_datetime(stdf['opening_date']);

#Remove duplicates
sdf = sdf.drop_duplicates();

#Check for duplicates in products and stores
print(pdf['category'].unique());
print(stdf['city'].unique());


#Merging DataFrames
df = pd.merge(sdf,pdf,on='sku_id',how='left');
df = pd.merge(df,stdf,on='store_id',how='left');
print(df.head(10));

#######################################################


#######################################################
#Data Analysis and Visualization

#1:How are sales changing over time? 

monthly_sales = df.groupby(df['date'].dt.to_period('M'))['total_value'].sum()
monthly_sales.index = monthly_sales.index.astype(str);
print(monthly_sales);


#visualization

plt.figure(figsize=(12,5));
plt.plot(monthly_sales.index,monthly_sales.values,marker = 'o',color = 'green');
plt.title('Monthly sales trend');
plt.xlabel('Month');
plt.ylabel('Total Sales');
plt.xticks(rotation=90);
plt.tight_layout();
plt.show();


#2:Which categories generate the highest sales and profit?

# profit = total_value - (cost_price * quantity) 

df['profit'] = df['total_value'] - (df['cost_price'] * df['quantity']);
category_performance = df.groupby('category').agg(total_sales=('total_value','sum'),total_profit=('profit','sum')).sort_values('total_sales',ascending=False);
print(category_performance);

#Visualization

x = np.arange(len(category_performance));
width = 0.35;
plt.figure(figsize=(12,5));
plt.bar(x - width/2, category_performance['total_sales'], width=width, label='Total Sales', color='blue');
plt.bar(x + width/2, category_performance['total_profit'], width=width, label='Total Profit', color='orange');
plt.xticks(x, category_performance.index, rotation=0);
plt.xlabel('Category');
plt.ylabel('Amount');
plt.title('Category-wise Sales vs Profit');
plt.legend();
plt.tight_layout();
plt.show();


#3:Which products are the most profitable?

df['profit'] = df['total_value'] - (df['cost_price'] * df['quantity']);
product_performance = df.groupby('subcategory').agg(total_sales=('total_value','sum'),total_profit=('profit','sum'))
product_performance = product_performance.sort_values('total_profit',ascending=False);
top10_profitable = product_performance.head(10);
print(top10_profitable);


#Visualization

plt.figure(figsize=(11,5));
plt.bar(top10_profitable.index,top10_profitable['total_profit'],color='green')
plt.xlabel('Products');
plt.ylabel('Total Profit');
plt.title('Top 10 most profitable products');
plt.xticks(rotation=90);
plt.tight_layout();
plt.show();


#4:which stores and cities are performing best?

#Store performance
store_performance = df.groupby('store_name')['total_value'].sum().sort_values(ascending=False);

#Visualization
plt.figure(figsize=(13,5));
plt.bar(store_performance.index,store_performance.values,color='purple');
plt.xlabel('Store Name');
plt.ylabel('Total Sales');
plt.title('Store-wise Sales Performance');
plt.xticks(rotation=90);
plt.tight_layout();
plt.show();

#City Performance
city_performance = df.groupby('city')['total_value'].sum().sort_values(ascending=False);

#Visualization
plt.figure(figsize=(13,5));
plt.bar(city_performance.index,city_performance.values,color='teal');
plt.xlabel('City');
plt.ylabel('Total Sales');
plt.title('City wise Sales Performance');
plt.xticks(rotation=90);
plt.tight_layout();
plt.show();


#5:Which Sales channel contributes the most revenue?
channel_performance = df.groupby('channel')['total_value'].sum().sort_values(ascending=False);

#Visualization
plt.figure(figsize=(8,5));
plt.bar(channel_performance.index,channel_performance.values,color='orange');
plt.xlabel('Sales Channel');
plt.ylabel('Total Sales');
plt.title('Channel wise revenue contribution');
plt.xticks(rotation=0);
plt.tight_layout();
plt.show();
#######################################################


#######################################################

#Ad-Hoc Analysis and final insights

#Inventory File
idf = pd.read_csv('bm_inventory.csv');
# print(idf.head());
# print(idf.info());

#1:Which high-selling products are at risk of stockout(low inventry)
product_sales = df.groupby('sku_id')['quantity'].sum().reset_index()
risk_df=product_sales.merge(idf,on='sku_id',how='left')
high_sales_low_stock = risk_df[(risk_df['quantity']>risk_df['quantity'].median()) & (risk_df['stock_on_hand']<risk_df['stock_on_hand'].median())]


#2:Which products have fallen below their reorder point?
low_stock = idf[idf['stock_on_hand']<idf['reorder_point']]
print(low_stock);


#3:Which products have high sales but low profit?
df['profit'] = df['total_value'] - (df['cost_price'] * df['quantity']);
product_summary = df.groupby('sku_name').agg(total_sales=('total_value','sum'),total_profit=('profit','sum'))
high_sales_low_profit = product_summary.loc[(product_summary['total_sales']>product_summary['total_sales'].median()) & (product_summary['total_profit']<product_summary['total_profit'].median())]

print(high_sales_low_profit);





#######################################################