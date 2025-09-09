import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# -------------------------------
# Load data
# -------------------------------
df = pd.read_csv("expenses.csv")

# Ensure date is datetime type
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month_name()

# -------------------------------
# Sidebar - Filters
# -------------------------------
st.sidebar.title("Filters")
months = st.sidebar.multiselect("Select Month(s):", df['Month'].unique(), default=df['Month'].unique())
categories = st.sidebar.multiselect("Select Category(s):", df['Category'].unique(), default=df['Category'].unique())
payment_modes = st.sidebar.multiselect("Select Payment Mode(s):", df['Payment Mode'].unique(), default=df['Payment Mode'].unique())

# Apply filters
filtered_df = df[(df['Month'].isin(months)) & 
                 (df['Category'].isin(categories)) & 
                 (df['Payment Mode'].isin(payment_modes))]

# -------------------------------
# Dashboard Title
# -------------------------------
st.title("💰 Personal Expense Tracker Dashboard")

# -------------------------------
# Key Metrics
# -------------------------------
total_spent = filtered_df['Amount Paid'].sum()
total_cashback = filtered_df['Cashback'].sum()
highest_expense = filtered_df['Amount Paid'].max()
lowest_expense = filtered_df['Amount Paid'].min()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Spent", f"${total_spent:,.2f}")
col2.metric("Total Cashback", f"${total_cashback:,.2f}")
col3.metric("Highest Expense", f"${highest_expense:,.2f}")
col4.metric("Lowest Expense", f"${lowest_expense:,.2f}")

st.markdown("---")

# -------------------------------
# Category Analysis
# -------------------------------
st.subheader("📊 Spending by Category")
category_spent = filtered_df.groupby("Category")['Amount Paid'].sum().sort_values(ascending=False)
st.bar_chart(category_spent)

# -------------------------------
# Payment Mode Analysis
# -------------------------------
st.subheader("💳 Spending by Payment Mode")
payment_spent = filtered_df.groupby("Payment Mode")['Amount Paid'].sum()
st.bar_chart(payment_spent)

# -------------------------------
# Monthly Spending Trend
# -------------------------------
st.subheader("📅 Monthly Spending Trend")
monthly_spent = filtered_df.groupby("Month")['Amount Paid'].sum()
monthly_spent = monthly_spent.reindex([
    'January','February','March','April','May','June',
    'July','August','September','October','November','December'
])
st.line_chart(monthly_spent.fillna(0))

# -------------------------------
# Top 5 Expensive Categories
# -------------------------------
st.subheader("🏆 Top 5 Categories by Spending")
top5 = category_spent.head(5)
fig, ax = plt.subplots()
ax.pie(top5, labels=top5.index, autopct='%1.1f%%', startangle=140, colors=plt.cm.Paired.colors)
ax.axis('equal')
st.pyplot(fig)

# -------------------------------
# Transactions with Cashback
# -------------------------------
st.subheader("🎁 Transactions with Cashback")
cashback_df = filtered_df[filtered_df['Cashback'] > 0].sort_values(by='Cashback', ascending=False)
st.dataframe(cashback_df[['Date','Category','Payment Mode','Amount Paid','Cashback']])

# -------------------------------
# High/Low Priority Categories
# -------------------------------
st.subheader("⚡ High / Low Priority Categories")
category_percentage = (category_spent / category_spent.sum() * 100).sort_values(ascending=False)
st.write("Category Contributions (%)")
st.dataframe(category_percentage)

st.markdown("---")

# -------------------------------
# Insights & Recommendations
# -------------------------------
st.subheader("💡 Insights & Recommendations")
most_expensive_category = category_spent.idxmax()
least_expensive_category = category_spent.idxmin()
st.write(f"1. Most expensive category: **{most_expensive_category}**")
st.write(f"2. Least expensive category: **{least_expensive_category}**")
st.write("3. Consider reducing spending in top categories or optimizing subscriptions.")
st.write("4. Track monthly trends to adjust budget and savings plans.")
st.write("5. Use cashback opportunities effectively to save money.")





