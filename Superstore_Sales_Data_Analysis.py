import pandas as pd

print("SuperStore Sales Data Analysis Project \n")
print("--------------------------------------")

#-----Creating Data Frame--------
df = pd.read_csv("C:/Users/91953/Desktop/Latha/DataScience/Superstore_Sales_Data_Analysis/Sample_Superstore_Cleaned_UTF8.csv")

for col in df.columns:
    print(col)


#------Sum of Sales Amount ----------------
sum_of_sales_amt = (df["Sales"].sum().round(2))

print("\nSum of Sales Amount : ",sum_of_sales_amt)


#-----Which category has highest sales---------
#print(df[["Category","Sales"]])

highest_sales = df.groupby("Category")["Sales"].sum()

print("\nHighest Sales Category is : ",highest_sales.idxmax(),"--  ",highest_sales.max())

#----Which Sub category has highest profit------

#print(df[["Category","Sub-Category","Profit"]])
highest_subCategory_Profits = df.groupby("Sub-Category")["Profit"].sum()
#print("\n\n",highest_subCategory_Profits)

#print("\nHighest sub-category is : ",highest_subCategory_Profits.idxmax(), "and profit is : \n", highest_subCategory_Profits.max())

#----Finding which region has highest sales ------

#print(df[["Region","Sales"]])

Sales_per_region = df.groupby("Region")["Sales"].sum()

#print(Sales_per_region)

#print("Highest Sales Region is : ", Sales_per_region.idxmax(), "---", Sales_per_region.max())

#-----Finding which city generates highest sales------
'''
print(df[["City","Sales"]])

Sales_per_city = df.groupby("City")["Sales"].sum().sort_values(ascending = False)

print(Sales_per_city)

print("Highest Sales City is : ",Sales_per_city.idxmax(), "---", Sales_per_city.max())
print("Lowest Sales City is : ", Sales_per_city.idxmin(), "---", Sales_per_city.min())
'''

#----Finding which segment generates highest profit----
'''
sales_per_segment = df.groupby("Segment")["Profit"].sum()
print(sales_per_segment)
print("Highest Profit Per Segment : ", sales_per_segment.idxmax(), "---", sales_per_segment.max())
print("Lowest Profit Per Segment : ", sales_per_segment.idxmin(), "---", sales_per_segment.min())
'''


#----Finding which sub category has highest loss-----
'''
highest_subCategory_Profits = df.groupby("Sub-Category")["Profit"].sum()
print("\n\n",highest_subCategory_Profits)

print("\n",highest_subCategory_Profits.idxmin(), " has highest loss of ", highest_subCategory_Profits.min())

'''


#-----Finding which region and category gives highest sales ----
'''
highest_sales_per_region_category = df.groupby(["Region","Category"])["Sales"].sum()
print(highest_sales_per_region_category)
print(highest_sales_per_region_category.idxmax(), " has highest sales of", highest_sales_per_region_category.max() )
'''

#-----Which month has highest sales------

'''
Ordered_date = pd.to_datetime(df["Order Date"])

#print(Ordered_date)

months = Ordered_date.dt.month_name()
#print(months)


df1 = pd.DataFrame()
df1["Month"] = months

df1["Sales"] = df["Sales"].copy()

monthly_sales = df1.groupby("Month")["Sales"].sum()
#print(df1)

print(monthly_sales)

print(monthly_sales.idxmax() , "has highest sales of ---", monthly_sales.max())

'''


#-----which category has the highest profit margin ?-----
'''
print(df[["Category", "Profit"]])
highest_profit = df.groupby("Category")["Profit"].sum()

print("\n", highest_profit.idxmax(),"has highest profit margin of --  ",highest_profit.max())
'''

#----Which product has highest sales , but low or negative profit?----
'''
#print(df[["Product Name", "Sales", "Profit"]])

result = df.groupby("Product Name")[["Sales","Profit"]].sum()

print(result)

typical_products = result[(result["Sales"] > result["Sales"].mean()) & (result["Profit"] <= 0)]

print(typical_products.sort_values(by = "Sales", ascending = False).head(5))
'''

#---------DOes higher Discount lead to higher sales ?-----

correlation = df["Discount"].corr(df["Sales"])

print(correlation)
print("\nInsight: The correlation between discount and sales is approximately -0.03, indicating a very weak relationship. This suggests that increasing discounts does not significantly impact sales.")
