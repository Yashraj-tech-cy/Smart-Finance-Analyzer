import streamlit as st
import pandas as pd

from src.data_processing import load_data
from src.categorization import categorize

# Load data
df = load_data()
df['Category'] = df['Description'].apply(categorize)

# Title
st.set_page_config(page_title="Finance Dashboard", layout="wide")
st.title("💰 Smart Finance Dashboard")

# =========================
# TOP CARDS (LIKE YOUR IMAGE)
# =========================
col1, col2, col3 = st.columns(3)

balance = df['Amount'].sum()
income = df[df['Amount'] > 0]['Amount'].sum()
expense = df[df['Amount'] < 0]['Amount'].sum()

col1.metric("💼 Total Balance", f"₹{balance:.2f}")
col2.metric("📈 Income", f"₹{income:.2f}")
col3.metric("📉 Expenses", f"₹{abs(expense):.2f}")

# =========================
# CATEGORY BREAKDOWN
# =========================
st.subheader("📊 Expense Distribution")

expense_df = df[df['Amount'] < 0]
category = expense_df.groupby('Category')['Amount'].sum() * -1

st.bar_chart(category)

# =========================
# MONTHLY GRAPH
# =========================
st.subheader("📈 Monthly Overview")

df['Month'] = df['Date'].dt.month
monthly = df.groupby('Month')['Amount'].sum()

st.line_chart(monthly)

# =========================
# RECENT TRANSACTIONS
# =========================
st.subheader("🧾 Recent Transactions")

st.dataframe(df.sort_values(by='Date', ascending=False).head(10))
