import pandas as pd
import streamlit as st

# Stremlit UI
st.title("Bank Performance Dashboard")


#Load data
df=pd.read_csv('/Users/akshay/Desktop/Akshay/Python/UPI CB Due UPI CB Due.csv')
st.write(df)


# Aggregate volume

final_df = df.groupby("Product").agg(
    total_txn=("txnid","count"),
    total_amount=("adjamount","sum")
).reset_index()

st.write(final_df)