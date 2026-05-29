import streamlit as st
import pandas as pd
import plotly.express as px

# Page Setup
st.set_page_config(page_title="Universal Insights Engine", page_icon="⚙️", layout="wide")
st.title("⚙️ Universal Data Insights Engine")
st.markdown("Upload any **CSV, Excel, or JSON** file to instantly auto-detect its structure and extract deep data metrics.")
st.markdown("---")

# 1. Flexible File Ingestion Layer (Accepts multiple extensions)
uploaded_file = st.file_uploader("Drop your dataset here", type=["csv", "xlsx", "json"])

if uploaded_file is not None:
    # Extract the file name extension
    file_name = uploaded_file.name
    df = None
    
    try:
        # Dynamic Multi-Format Router
        if file_name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
            st.toast("Detected Format: CSV Standard Text Matrix", icon="📝")
            
        elif file_name.endswith('.xlsx'):
            df = pd.read_excel(uploaded_file)
            st.toast("Detected Format: Microsoft Excel Workbook", icon="📊")
            
        elif file_name.endswith('.json'):
            df = pd.read_json(uploaded_file)
            st.toast("Detected Format: JSON Structured Object Trees", icon="🌐")
            
    except Exception as e:
        st.error(f"Error parsing file: {e}. Please ensure the data structure is well-formed.")
    
    # Process only if the data was successfully converted into a Pandas DataFrame
    if df is not None:
        st.success(f"Successfully loaded `{file_name}` into the analysis engine!")
        
        # 2. Universal Metadata Snapshots
        st.subheader("📋 Dataset Health Audit")
        total_rows, total_cols = df.shape
        total_missing = df.isnull().sum().sum()
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Records (Rows)", f"{total_rows:,}")
        col2.metric("Features Detected (Columns)", total_cols)
        col3.metric("Empty (Null) Cells", f"{total_missing:,}")
        
        with st.expander("👀 View Table Preview"):
            st.dataframe(df.head())
            
        st.markdown("---")
        
        # 3. Dynamic Attribute Profiling Studio
        st.subheader("💡 Feature Deep Dive")
        selected_column = st.selectbox("Select an attribute to inspect:", df.columns)
        
        if selected_column:
            col_data = df[selected_column]
            data_type = str(col_data.dtype)
            
            left_pane, right_pane = st.columns([1, 2])
            
            with left_pane:
                st.markdown(f"**Data Type:** `{data_type}`")
                missing_count = col_data.isnull().sum()
                missing_pct = (missing_count / total_rows) * 100
                st.markdown(f"**Missingness Rate:** {missing_count} ({missing_pct:.2f}%)")
                
                # Check column characteristics and generate insights
                if col_data.dtype in ['int64', 'float64']:
                    st.markdown("### 🔢 Descriptive Summary Matrix")
                    st.write(col_data.describe().to_frame().T)
                    
                    # Outlier flagging logic (IQR rule)
                    q1 = col_data.quantile(0.25)
                    q3 = col_data.quantile(0.75)
                    iqr = q3 - q1
                    outliers = col_data[(col_data < (q1 - 1.5 * iqr)) | (col_data > (q3 + 1.5 * iqr))].count()
                    
                    if outliers > 0:
                        st.warning(f"⚠️ **Anomaly Alert:** Found **{outliers}** statistical outliers in this numeric distribution.")
                else:
                    st.markdown("### 🔤 Category Frequency Breakdown")
                    st.markdown(f"**Unique Labels:** {col_data.nunique()}")
                    st.write(col_data.value_counts().head(5).to_frame())
            
            with right_pane:
                st.markdown("### 📊 Dynamic Visualization Studio")
                
                if col_data.dtype in ['int64', 'float64']:
                    chart_options = ["Histogram", "Box Plot", "Line Chart"]
                    chosen_chart = st.selectbox("Choose Visual Mapping:", chart_options)
                    
                    if chosen_chart == "Histogram":
                        fig = px.histogram(df, x=selected_column, title=f"Distribution Profile: {selected_column}", color_discrete_sequence=['#4A90E2'])
                    elif chosen_chart == "Box Plot":
                        fig = px.box(df, y=selected_column, title=f"Spread & Outlier Map: {selected_column}", color_discrete_sequence=['#E74C3C'])
                    elif chosen_chart == "Line Chart":
                        fig = px.line(df, y=selected_column, title=f"Sequential Trend Over Time: {selected_column}", color_discrete_sequence=['#F1C40F'])
                else:
                    chart_options = ["Bar Chart", "Donut Chart"]
                    chosen_chart = st.selectbox("Choose Visual Mapping:", chart_options)
                    category_counts = col_data.value_counts().reset_index().head(10)
                    
                    if chosen_chart == "Bar Chart":
                        fig = px.bar(category_counts, x=selected_column, y='count', title=f"Top 10 High-Frequency Labels: {selected_column}", color_discrete_sequence=['#2ECC71'])
                    elif chosen_chart == "Donut Chart":
                        fig = px.pie(category_counts, names=selected_column, values='count', title=f"Proportional Share: {selected_column}", hole=0.4)
                
                st.plotly_chart(fig, use_container_width=True)
else:
    st.info("💡 Engine standing by. Upload a .csv, .xlsx, or .json file above to trigger the automated parsing engine.")