import pandas as pd
superstore = pd.read_excel("sample_-_superstore.xls")
print(superstore)
# Data Inspection:
superstore.info()
print(superstore.shape)
print(superstore.columns)
print(superstore.index)
print(superstore.head())

print(superstore.isnull())
print(superstore.isnull().sum())
print(superstore.duplicated())
print(superstore.dtypes)

Discount_values_max = superstore["Discount"].max()
print(Discount_values_max)

Discount_values_min = superstore["Discount"].min()
print(Discount_values_min)

Quantity_max = superstore["Quantity"].max()
print(Quantity_max)

Quantity_min = superstore["Quantity"].min()
print(Quantity_min)

sales_max = superstore["Sales"].max()
print(sales_max)

sales_min = superstore["Sales"].min()
print(sales_min)

valid_dates = superstore["Ship Date"] < superstore["Order Date"]
print(valid_dates)

print(superstore["Postal Code"].isnull())
print(superstore["Postal Code"])

print(superstore.loc[10193, ["City", "Country/Region", "State/Province"]])
print(superstore.loc[10193, ["Order ID", "Customer Name"]])

unique_values = len(superstore["Postal Code"].unique())
print(unique_values)

print(superstore["Postal Code"].value_counts())

print(superstore["Postal Code"].isnull())

profit_max = superstore["Profit"].max()
print(profit_max)

profit_min = superstore["Profit"].min()
print(profit_min)

print(superstore["Order ID"].isnull())
print(superstore["Order ID"].value_counts())

print(superstore["Product ID"].isnull())
print(superstore["Product ID"].value_counts())

Unique_id = len(superstore["Order ID"].unique())
print(Unique_id)

unique_id = len(superstore["Product ID"].unique())
print(unique_id)

customer_id = len(superstore["Customer ID"].unique())
print(customer_id)

relationship = superstore.groupby("Customer ID")["Customer Name"].nunique()
print(relationship)

relation = superstore.groupby("Product ID")["Product Name"].nunique()
print(relation)

print(superstore["Ship Mode"].value_counts())

print(superstore["Segment"].value_counts())

print(superstore["Category"].value_counts())

print(superstore["Region"].value_counts())

zero_values = len(superstore[superstore["Sales"] == 0])
print(zero_values)

profit_zero_value = len(superstore[superstore["Profit"] == 0])
print(profit_zero_value)

print(superstore.describe())

import numpy as np
infinite_sales_count = np.isinf(superstore["Sales"]).sum()
print(infinite_sales_count)

infinite_profit_count = np.isinf(superstore["Profit"]).sum()
print(infinite_profit_count)

filtered_postal_values = superstore[superstore["Postal Code"] == 6810]
print(filtered_postal_values)
print(filtered_postal_values[["City", "State/Province", "Country/Region"]])

future_Dates_orders = superstore[superstore["Order Date"] > "2026-12-19"]
print(future_Dates_orders)
future_Dates_orders_Quantity = len(superstore[superstore["Order Date"] > "2026-12-19"])
print(future_Dates_orders_Quantity)

maximum_order_date = superstore["Order Date"].max()
print(maximum_order_date)

maximum_ship_date = superstore["Ship Date"].max()
print(maximum_ship_date)

future_ship_dates_count = len(superstore[superstore["Ship Date"] > "2026-12-19"])
print(future_ship_dates_count)

minimum_order_data = superstore["Order Date"].min()
print(minimum_order_data)

minimum_ship_data = superstore["Ship Date"].min()
print(minimum_ship_data)

days = superstore["Ship Date"] - superstore["Order Date"]
print(days)

maximum_days = days.max()
print(maximum_days)

minimum_days = days.min()
print(minimum_days)

avaerage_shipping_duration = days.mean()
print(avaerage_shipping_duration)

negative_value = days < pd.to_timedelta(0)
print(negative_value.sum())

postal_code = superstore["Postal Code"].astype(str).str.len()
print(postal_code)

four_digits_values = superstore[postal_code == 4]
print(four_digits_values[["Postal Code", "City", "State/Province", "Country/Region"]])

five_digits_values = superstore[postal_code >= 5]
print(five_digits_values[["Postal Code", "Country/Region"]])

five_digit =superstore[postal_code < 5]
print(five_digit[["Postal Code", "Country/Region"]])

superstore["Postal Code Clean"] = superstore["Postal Code"].astype(str)
print(superstore)

four_digits_mask = (
    (superstore["Postal Code Clean"].str.len() == 4) & (superstore["Postal Code Clean"].str.isdigit())
)
print(superstore.loc[four_digits_mask, ["Postal Code", "Postal Code Clean", "City", "State/Province"]])
print(superstore.loc[four_digits_mask, "Country/Region"].value_counts())
superstore.loc[four_digits_mask, "Postal Code Clean"] = superstore.loc[four_digits_mask, "Postal Code Clean"].str.zfill(5) 
print(superstore.loc[four_digits_mask, ["Postal Code", "Postal Code Clean", "City"]])
print(superstore["Postal Code Clean"].tail(10))

remaning = ((superstore["Postal Code Clean"].str.len()== 4) & (superstore["Postal Code Clean"].str.isdigit()))
print(remaning.sum())

print("Total Unique Cites:", superstore["City"].nunique())
print(superstore["City"].value_counts().head(10))
city_space = superstore["City"].str.strip()
print((superstore["City"] != city_space).sum())

print("Unique States:", superstore["State/Province"].nunique())
print(superstore["State/Province"].value_counts().head(10))
states_space = superstore["State/Province"].str.strip()
print((superstore["State/Province"] != states_space).sum())

print(superstore["Region"].value_counts())
print("Unique Regions:", superstore["Region"].nunique())
region_space = superstore["Region"].str.strip()
print((superstore["Region"]!= region_space).sum())

print(superstore["Category"].value_counts())
print("Unique Categories:", superstore["Category"].nunique())
category_space = superstore["Category"].str.strip()
print((superstore["Category"]!= category_space).sum())

# Missing Values: No Issue Found
# Duplicate Records: No Issue Found
# Data types: Correct
# Numeric ranges: checked
# Date Validation: checked
# Customer/Product ID Consistency: Checked
# Postal Codes: 438 US zip codes corrected in new Column.
# City/State extra Spaces: 0 found
# Region/Category: Frequency Checked.

superstore.info()

# Data Cleaning:
superstore_clean = superstore.copy()
superstore_clean = superstore_clean.drop(columns=["Row ID"])
superstore_clean = superstore_clean.drop(columns=["Postal Code"])
print(superstore_clean.columns)
print(superstore_clean.isnull())
print(superstore_clean.duplicated())
superstore_clean.info()
print(superstore.shape[0])
print(superstore.shape[1])
print(superstore_clean.shape[0])
print(superstore_clean.shape[1])

total_sales = superstore_clean["Sales"].sum()
print("Total Sales:", total_sales.round(2))
total_profit = superstore_clean["Profit"].sum()
print("Total Profit:", total_profit.round(2))
profit_margin = (total_profit / total_sales) * 100
print("Profit Margin:", profit_margin.round(2))

category_wise_sales = superstore_clean.groupby("Category")["Sales"].sum()
print("Category Wise Sales:", category_wise_sales.round(2))

category_wise_profit = superstore_clean.groupby("Category")["Profit"].sum()
print("Category Wise Profit:", category_wise_profit.round(2))

category_wise_profit_margin = (category_wise_profit / category_wise_sales) * 100
print("Category Wise Profit Margin:",category_wise_profit_margin.round(2))

region_wise_sales = superstore_clean.groupby("Region")["Sales"].sum()
print("Region Wise Sales:", region_wise_sales.round(2))

region_wise_profit = superstore_clean.groupby("Region")["Profit"].sum()
print("Region Wise Profit:", region_wise_profit.round(2))

region_wise_profit_margin = (region_wise_profit / region_wise_sales) * 100
print("Region Wise Profit Margin:", region_wise_profit_margin.round(2))

segment_wise_sales = superstore_clean.groupby("Segment")["Sales"].sum()
print("Segment Wise Sales:", segment_wise_sales.round(2))

segment_wise_profit = superstore_clean.groupby("Segment")["Profit"].sum()
print("Segment_wise_Profit:", segment_wise_profit.round(2))

segment_wise_profit_margins = (segment_wise_profit / segment_wise_sales) * 100
print("Segment Wise Profit Margin:",segment_wise_profit_margins.round(2))

ship_mode_sales = superstore_clean.groupby("Ship Mode")["Sales"].sum()
print("Ship Mode Sales:", ship_mode_sales.round(2))

ship_mode_profit = superstore_clean.groupby("Ship Mode")["Profit"].sum()
print("Ship Mode Profit:", ship_mode_profit.round(2))

ship_mode_profit_margin = (ship_mode_profit / ship_mode_sales) * 100
print("Ship Mode Profit Margin:", ship_mode_profit_margin.round(2))

customer_wise_sales = superstore_clean.groupby("Customer Name")["Sales"].sum()
customer_wise_profit = superstore_clean.groupby("Customer Name")["Profit"].sum()
print("Customer Wise Sales:", customer_wise_sales.round(2))
print("Customer Wise Profit:", customer_wise_profit.round(2))
print("Customer Wise Sales Analysis:", customer_wise_sales.round(2).sort_values(ascending=False).head(10))
print("Customer Wise Profit Analysis:", customer_wise_profit.round(2).sort_values(ascending=False).head(10))

sub_category_wise_sales = superstore_clean.groupby("Sub-Category")["Sales"].sum()
sub_category_wise_profit = superstore_clean.groupby("Sub-Category")["Profit"].sum()
print("Sub Category Wise Analysis:", sub_category_wise_sales.round(2))
print("Sub Category Wise Profit:", sub_category_wise_profit.round(2))
print("Top 5 Sub Category Sales:", sub_category_wise_sales.round(2).sort_values(ascending=False).head(5))
print("Top 5 Sub Category Profit:", sub_category_wise_profit.round(2).sort_values(ascending=False).head(5))

discount_analysis = superstore_clean.groupby("Category")["Discount"].mean()
print("Category Wise Discount:", discount_analysis.round(2))

discount_sales_analysis = superstore_clean.groupby("Discount")["Sales"].sum()
print("Discount Sales Analysis:", discount_sales_analysis.round(2))

discount_profit_analysis = superstore_clean.groupby("Discount")["Profit"].sum()
print("Discount Profit Analysis:", discount_profit_analysis.round(2))

superstore_clean["Month_Names"] = superstore_clean["Order Date"].dt.month_name() 
print(superstore_clean)
superstore_clean["Year Names"] = superstore_clean["Order Date"].dt.year
print(superstore_clean)

superstore_clean = superstore_clean.set_index("Order Date")
total_month_sales = superstore_clean["Sales"].resample("ME").sum()
print("Month Wise Sales:", total_month_sales.round(2))

total_month_profit = superstore_clean["Profit"].resample("ME").sum()
print("Total Month Profit:", total_month_profit.round(2))

monthly_profit_margins = (total_month_profit / total_month_sales)* 100
print("Monthly Profit Margins:", monthly_profit_margins)

yearly_sales_trend = superstore_clean["Sales"].resample("YE").sum()
print("Yearly Sales Trend:", yearly_sales_trend.round(2))

yearly_profit_trend = superstore_clean["Profit"].resample("YE").sum()
print("Yearly Profit Trend:", yearly_profit_trend.round(2))

yearly_profit_margins = (yearly_profit_trend / yearly_sales_trend) * 100
print("Yearly Profit Margins:", yearly_profit_margins.round(2))

region_wise_monthly_sales = superstore_clean.groupby(["Year Names", "Month_Names", "Region"])["Sales"].sum()
print(region_wise_monthly_sales.round(2))

reigon_wise_monthly_sale = pd.pivot_table(
    superstore_clean,
    values="Sales",
    index=["Year Names", "Month_Names"],
    columns="Region",
    aggfunc="sum",
    fill_value=0
)
print("Region Wise Monthly Sales:",reigon_wise_monthly_sale.round(2))

region_wise_monthly_profit = pd.pivot_table(
    superstore_clean,
    values="Profit",
    index=["Year Names", "Month_Names"],
    columns="Region",
    aggfunc="sum",
    fill_value=0
)
print("Region Wise Monthly Profit:",region_wise_monthly_profit.round(2))

product_wise_sales = superstore_clean.groupby("Product Name")["Sales"].sum()
print("Top 10 Product Sales:", product_wise_sales.round(2).sort_values(ascending=False).head(10))

product_wise_profit = superstore_clean.groupby("Product Name")["Profit"].sum()
print("Top 10 Product Profit:", product_wise_profit.round(2).sort_values(ascending=False).head(10))

bottom_product_sales = superstore_clean.groupby("Product Name")["Sales"].sum()
print("Bottom 10 Product Sales:", bottom_product_sales.round(2).sort_values(ascending=True).head(10))

bottom_product_profit = superstore_clean.groupby("Product Name")["Profit"].sum()
print("Bottom 10 Product Profit:", bottom_product_profit.round(2).sort_values(ascending=True).head(10))

top_product_quantity = superstore_clean.groupby("Product Name")["Quantity"].sum()
print("Top 10 Product By Quantity:", top_product_quantity.round(2).sort_values(ascending=False).head(10))

total_staples = superstore_clean[superstore_clean["Product Name"] == "Staples"][["Sales", "Profit"]].sum()
print(total_staples.round(2))

total_product_wise_sales = superstore_clean.groupby("Product Name")["Sales"].sum()
total_product_wise_profit = superstore_clean.groupby("Product Name")["Profit"].sum()
total_product_wise_profit_margins = (total_product_wise_profit / total_product_wise_sales) * 100
print("Top 10 Product Wise Profit Margins:", total_product_wise_profit_margins.round(2).sort_values(ascending=False).head(10))

product_sales_profit = pd.concat(
    [total_product_wise_sales,
    total_product_wise_profit],
    axis=1
)
print(product_sales_profit)

top_10_margins_details = product_sales_profit[
    product_sales_profit.index.isin(total_product_wise_profit_margins.index)
]
print(top_10_margins_details.round(2))

category_wise_products = superstore_clean.groupby(["Category", "Product Name"])["Sales"].sum().sort_values(ascending=False)
print(category_wise_products.head(1))
print(category_wise_products["Furniture"].head(1))
print(category_wise_products["Office Supplies"].head(1))
print(category_wise_products["Technology"].head(5))
print(category_wise_products["Furniture"].head(5))
print(category_wise_products["Office Supplies"].head(5))
print(category_wise_products["Technology"].sort_values(ascending=True).head(5))
print(category_wise_products["Furniture"].sort_values(ascending=True).head(5))
print(category_wise_products["Office Supplies"].sort_values(ascending=True).head(5))
category_wise_products_profit = superstore_clean.groupby(["Category", "Product Name"])["Profit"].sum().sort_values(ascending=True)
print(category_wise_products_profit["Technology"].head(5))
print(category_wise_products_profit["Furniture"].head(5))
print(category_wise_products_profit["Office Supplies"].head(5))
print(category_wise_products_profit["Technology"].sort_values(ascending=False).head(5))
print(category_wise_products_profit["Furniture"].sort_values(ascending=False).head(5))
print(category_wise_products_profit["Office Supplies"].sort_values(ascending=False).head(5))
print(category_wise_products_profit.sort_values(ascending=False).head(5))

# Business Findings & Recommendations:
# 1. Discount Restructuring
# The company shoudl review and restructure its dicount strategy for the furniture category.
# Instead of offering discounts without proper evaluation, management should consider product 
# costs and profit margins before applying discounts.
# 2. Review of Loss-Making Products:
# The Company should carefully review loss-making products by analyzing their purchase costs, selling prices and
# overall profitability.
# If a product consistently generates losses and there is no parctical way to make it profitable, management should
# consider discontinuing it. Otherwise, the company should revise its pricing strategy to improve profitability.
# 3. Improving Central Region Profitability
# The company should investigate the reasons behind the low profit margin in the central region.
# Management should:
# Review discount policies and reduce unnecessary discounts.
# identify loss-making products and sub-categories.
# Analyze operating and shipping costs.
# Focus on promoting products with higher profit margins.
# Review pricing strategies to improve overall profitability.
# The goal is to increase the central Region's profit margin while maintaining healthy sales performance.
# 4 Sub-Category-wise Profitability:
# According to my Analysis:
# Tables : -$17,753.21 Generates Highest loss than any other.
# Bookcases: -$3,632.07
# Supplies: -$1,171.39
# Copiers: $ 56,093.94 Generates Highest Profit.
# Improving Sub-Category Profitability
# The Company should review the profitability of its underperforming sub-categories, particularly Tables,
# which generates the highest loss.
# Management Should:
# Review the pricing and cost structure of Tables products.
# Analyze the impact of discounts on profitability.
# Identify products that consistently generate losses.
# Consider revising prices or negotiating better purchase costs.
# Focus on promoting highly profitable sub-categories such as Copiers.
# The Objective is to reduce Losses and improve overall product profitability.
# 5. Optimizing Discount Strategy
# The company should carefully evaluate its discount strategy, as higher discount levels are associated with negative
# aggregate profits inthe analyzed data.
# Management Should:
# Review discount levels of 30% and above.
# Aviod offering excessive discounts without evaluating product profitability.
# Set discount limits based on product costs and profit margins.
# Monitor the impact of discounts on overall profitability.
# Evaluate discount strategies separetely for different product categories.
# The objective is to increase sales without sacrificing overall profitability.
# 6 Improving Customer Profitability
# The Company should evaluate customer profitability instead of focusing only on total sales.
# Management Should:
# Identify customers who generate high sales but low or negative profits.
# Review discounts and costs associated with these customers.
# Evaluate whether pricing adjustments are necessary.
# Develop strategies to retain profitable customers.
# Monitor customer-level profitability regularly.
# The objective is to build profitable customer relationships rather than focusing only on increasing sales revenue.
# 7. Improving Product Performance
# The Company should regularly monitor product-level profitability to identify its best-performing and loss-making products.
# Focus on promoting high-profit products such as the canon imageClass 2200 Advanced Copier.
# Investigate the reasons behind significant losses from products such as the Cubify Cubex 3D printer.
# Review Product pricing, purchase costs, and discount structures.
# Consider discounting products that consistently generate losses and cannot be made profitable.
# Use product profitability analysis to support inventory and share decisions.
# The Objective is to increase revenue from profitable products while reducing losses from underperforming products.

superstore_clean.to_excel("Superstore_Analysis_Report.xlsx", sheet_name="Cleaned_Data", index=False)

category_analysis = pd.concat([category_wise_sales, category_wise_profit, category_wise_profit_margin], axis=1)
print(category_analysis)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace") as writer:
    category_analysis.to_excel(writer,sheet_name="Category_Analysis")

region_analysis = pd.concat([
    region_wise_sales,
    region_wise_profit,
    region_wise_profit_margin
], axis=1)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace") as writer:
    region_analysis.to_excel(writer, sheet_name="Region_Analysis")

segment_analysis = pd.concat([
    segment_wise_sales,
    segment_wise_profit,
    segment_wise_profit_margins
], axis=1)
print(segment_analysis)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace") as writer:
    segment_analysis.to_excel(writer, sheet_name="Segment_Analysis")

subcategory_analysis = pd.concat([
    sub_category_wise_sales,
    sub_category_wise_profit
], axis=1)
print(subcategory_analysis)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace") as writer:
    subcategory_analysis.to_excel(writer, sheet_name="SubCategory_Analysis")

customer_analysis = pd.concat([
    customer_wise_sales,
    customer_wise_profit
], axis=1)
print(customer_analysis)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace") as writer:
    customer_analysis.to_excel(writer, sheet_name="Customer_Analysis")

product_analysis = pd.concat([
    product_wise_sales,
    product_wise_profit
], axis=1)
print(product_analysis)

with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace")as writer:
    product_analysis.to_excel(writer, sheet_name="Product_Analysis")

discount_report = pd.concat([
    discount_analysis,
    discount_sales_analysis,
    discount_profit_analysis
], axis=1)
with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace")as writer:
    discount_report.to_excel(writer, sheet_name="Discount_Report")

monthly_analysis = pd.concat([
    total_month_sales,
    total_month_profit,
    monthly_profit_margins
], axis=1)
with pd.ExcelWriter("Superstore_Analysis_Report.xlsx", mode="a", engine="openpyxl",
if_sheet_exists="replace")as writer:
    monthly_analysis.to_excel(writer, sheet_name="Monthly_Analysis")

