import streamlit as st
import os
import io
import pandas as pd

from dotenv import load_dotenv
from google import genai
load_dotenv()
mykey = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=mykey)
st.title("AI Financial Analyzer")

st.divider()

st.badge("Mayank Aur Code")

st.markdown(
    "Get Your AI-Powered Decision Making analysis for finance"
)

upload = st.file_uploader(
    "Upload your csv finance file that you want to analyze with AI",
    type=["csv"]
)

if upload:
    df = pd.read_csv(upload)
    tab1,tab2, tab3 = st.tabs(["Raw Data","Cleaned Data","AI-Insights"])
    with tab1:
        st.subheader("Raw Data")
        st.dataframe(df)
    with tab2:
        st.subheader("Cleaned Data")
        df.columns = df.columns.str.strip().str.replace(" ","-").str.lower()
        df["amount"]= pd.to_numeric(df["amount"],errors="coerce")
        df["category"] = df["category"].str.strip().str.replace(" ","-").str.lower()
        df["description"] =df["description"].str.strip().str.replace(" ","-").str.lower()
        df.dropna(subset=["amount"], inplace=True) # Drop rows where 'amount' is NaN and inplace=True used because we want to modify the original DataFrame directly
        st.dataframe(df)
    with tab3:
            st.subheader("Gemini AI Insights")
            prompt =f"""Analyze the following financial data and provide insights, trends, and recommendations based on the information provided.
            Here is the data:{df.to_csv(index=False)}"""
            try:
                response   = client.models.generate_content(
                    model ="gemini-3.5-flash-lite",
                    contents = prompt
                )
                st.success("analysis completed!")
                
                st.markdown("## Analysis Results")
                
                if response.text:
                    st.markdown(response.text)
                else:
                    st.warning("Gemini returned no text response.")
            except Exception as e:
                st.error(f"An error occurred during analysis: {str(e)}")
