import streamlit as st
import pandas as pd
import requests
import plotly.express as pl
st.set_page_config(page_title="sales forecast",layout="wide")
st.title("Sales forecasting")
df=pd.read_csv("D:\SALES FORECASTING\supply_chain_data_updated.csv")

tab1,tab2,tab3=st.tabs(["Forecasting","Inventory","Sentiment_Analysis"])
with tab1:
    st.header("Future Forecastings")
    prdid=st.text_input("Enter the Product ID: ")
    submit=st.button("Get the Forecasting")
    if submit:
        res=requests.get(f"http://127.0.0.1:8000/forecast/{prdid}")
        if res.status_code==200:
            df=pd.DataFrame(res.json())
            st.success("Data Loaded successfully and waiting for forecasting")

            grp=pl.line(df,x="ds",y="yhat",title="Next_30 Days Forecasting")
            st.plotly_chart(grp)
            st.dataframe(df)
with tab2:
    st.header("Inventory Details")
    prdid=st.text_input("Enter the product id")
    if (st.button("Give inventory Details")):
          res=requests.get(f"http://127.0.0.1:8000/inventory/{prdid}")
          response=res.json()
          st.write(f"Product_id: {prdid}")
          st.write(f"Current Quantity : {response['Current Quantity']}")
          st.write(f"Daily Avg: {response['Daily Avg']}")
          st.write(f"Reorder Quantity: {response['Reorder Quantity']}")
with tab3:
  
    
    st.header("Sentiment Analysis")

    user_input = st.text_input("Enter your text for sentiment analysis", key="sentiment_input")

    if st.button("Give the sentiment"):
        if user_input.strip():
            try:
                # Send as query parameter instead of JSON body
                res = requests.post(
                    f"http://127.0.0.1:8000/analysis?text={user_input}"
                )
                if res.status_code == 200:
                    response = res.json()

                    st.write(f"Text: {response['text']}")
                    st.write(f"Sentiment: {response['Sentiment']}")
                    st.write(f"Statement: {response['Statement']}")
                else:
                    st.error(f"Backend error {res.status_code}")
            except Exception as e:
                st.error(f"Request failed: {e}")
        else:
            st.warning("Please enter some text.")
