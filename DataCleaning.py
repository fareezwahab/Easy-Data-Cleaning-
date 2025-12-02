import streamlit as st
import pandas as pd
import numpy as np
import io

st.set_page_config(page_title="Data Cleaning Make Easy", layout="wide")

st.title("☁️ Data Cleaning Web Make Easy")
st.write("Upload your file and clean your data easily.")

# ----------------------------------
# 1. FILE UPLOADER
# ----------------------------------
uploaded_file = st.file_uploader("Upload CSV or Excel file", type=["csv", "xlsx"])

if uploaded_file:
    # Read file based on type
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.success("File uploaded successfully!")
    st.subheader("🔍 Data Preview")
    st.dataframe(df.head())

    # Make a copy for cleaning
    cleaned_df = df.copy()

    # ----------------------------------
    # 2. SHOW MISSING VALUES + DUPLICATES
    # ----------------------------------
    st.header("📌 Data Quality Overview")

    st.subheader("🔹 Missing Values")
    st.dataframe(df.isna().sum())

    st.subheader("🔹 Duplicate Records Count")
    st.write(df.duplicated().sum())

    # ----------------------------------
    # 3. REMOVE MISSING VALUES
    # ----------------------------------
    st.header("🧽 Cleaning Options")

    if st.button("Remove Missing Values (Drop NA Rows)"):
        cleaned_df = cleaned_df.dropna()
        st.success("All rows with missing values removed!")
        st.dataframe(cleaned_df.head())

    # ----------------------------------
    # 4. HANDLE MISSING VALUES
    # ----------------------------------
    st.subheader("⚙️ Handle Missing Values")

    handle_option = st.selectbox(
        "Choose a strategy",
        ["None", "Fill with Mean", "Fill with Median", "Fill with Mode", "Fill with 0"]
    )

    if handle_option != "None":
        if st.button("Apply Missing Value Handling"):
            for col in cleaned_df.columns:
                if cleaned_df[col].isna().sum() > 0:
                    if handle_option == "Fill with Mean" and cleaned_df[col].dtype != 'object':
                        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())
                    elif handle_option == "Fill with Median" and cleaned_df[col].dtype != 'object':
                        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
                    elif handle_option == "Fill with Mode":
                        cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])
                    elif handle_option == "Fill with 0":
                        cleaned_df[col] = cleaned_df[col].fillna(0)

            st.success(f"Missing values handled using: **{handle_option}**")
            st.dataframe(cleaned_df.head())

    # ----------------------------------
    # 5. REMOVE DUPLICATE RECORDS
    # ----------------------------------
    if st.button("Remove Duplicate Records"):
        before = cleaned_df.shape[0]
        cleaned_df = cleaned_df.drop_duplicates()
        after = cleaned_df.shape[0]
        st.success(f"{before - after} duplicate rows removed!")
        st.dataframe(cleaned_df.head())

    # ----------------------------------
    # 6. DOWNLOAD CLEANED FILE
    # ----------------------------------
    st.header("📥 Download Cleaned File")

    download_format = st.selectbox("Choose file format", ["CSV", "Excel"])

    if download_format == "CSV":
        csv_data = cleaned_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download Cleaned CSV",
            data=csv_data,
            file_name="cleaned_file.csv",
            mime="text/csv"
        )

    if download_format == "Excel":
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            cleaned_df.to_excel(writer, index=False, sheet_name="CleanedData")

        st.download_button(
            label="Download Cleaned Excel",
            data=buffer,
            file_name="cleaned_file.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )

else:
    st.info("Please upload a file to begin.")
