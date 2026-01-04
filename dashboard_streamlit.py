#!/usr/bin/env python3
"""
Streamlit Dashboard for CSV Visualization

An interactive web dashboard for exploring and visualizing CSV data.
Run with: streamlit run dashboard_streamlit.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import io
import csv

# Optional import for encoding detection
try:
    import chardet
    HAS_CHARDET = True
except ImportError:
    HAS_CHARDET = False

# Page configuration
st.set_page_config(
    page_title="CSV Visualizer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stDataFrame {
        font-size: 0.9rem;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">📊 CSV Data Visualizer</h1>', unsafe_allow_html=True)

# Sidebar for file upload and settings
with st.sidebar:
    st.header("📁 Data Input")
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload a CSV file",
        type=['csv'],
        help="Upload your CSV file to start visualizing"
    )
    
    # Or load example data
    use_example = st.checkbox("Use example data", value=False)
    
    st.divider()
    st.header("⚙️ CSV Settings")
    
    # CSV parsing options (only show if file is uploaded)
    if uploaded_file is not None:
        # Delimiter selection
        delimiter_options = {
            "Auto-detect": None,
            "Comma (,)": ",",
            "Semicolon (;)": ";",
            "Tab": "\t",
            "Pipe (|)": "|",
            "Space": " "
        }
        selected_delimiter = st.selectbox(
            "Delimiter",
            options=list(delimiter_options.keys()),
            index=0,
            help="Select the character that separates columns in your CSV file"
        )
        delimiter = delimiter_options[selected_delimiter]
        
        # Encoding selection
        encoding_options = {
            "Auto-detect": None,
            "UTF-8": "utf-8",
            "UTF-8 with BOM": "utf-8-sig",
            "Latin-1 (ISO-8859-1)": "latin-1",
            "Windows-1252": "windows-1252",
            "ASCII": "ascii"
        }
        selected_encoding = st.selectbox(
            "Encoding",
            options=list(encoding_options.keys()),
            index=0,
            help="Select the character encoding of your CSV file"
        )
        encoding = encoding_options[selected_encoding]
        
        # Header option
        has_header = st.checkbox(
            "First row is header",
            value=True,
            help="Check if the first row contains column names"
        )
    else:
        delimiter = None
        encoding = None
        has_header = True
    
    st.divider()
    st.header("⚙️ Display Settings")
    
    # Display options
    show_raw_data = st.checkbox("Show raw data", value=True)
    show_statistics = st.checkbox("Show statistics", value=True)
    show_visualizations = st.checkbox("Show visualizations", value=True)

# Helper functions for CSV detection
def detect_delimiter(file_content, encoding='utf-8'):
    """Auto-detect CSV delimiter by analyzing the first few lines."""
    try:
        if isinstance(file_content, str):
            sample = file_content[:8192]  # First 8KB
        else:
            # Reset file pointer if it's a file object
            if hasattr(file_content, 'seek'):
                pos = file_content.tell()
                file_content.seek(0)
                sample = file_content.read(8192).decode(encoding, errors='ignore')
                file_content.seek(pos)
            else:
                sample = file_content[:8192].decode(encoding, errors='ignore')
        
        # Common delimiters to test
        delimiters = [',', ';', '\t', '|', ' ']
        delimiter_counts = {}
        
        for delim in delimiters:
            # Count occurrences in first few lines
            lines = sample.split('\n')[:5]
            counts = [line.count(delim) for line in lines if line.strip()]
            if counts:
                delimiter_counts[delim] = sum(counts) / len(counts)
        
        # Return delimiter with highest average count
        if delimiter_counts:
            detected = max(delimiter_counts, key=delimiter_counts.get)
            # Only return if it appears frequently enough
            if delimiter_counts[detected] > 1:
                return detected
        
        return ','  # Default to comma
    except Exception:
        return ','  # Default to comma on error

def detect_encoding(file_content):
    """Auto-detect file encoding using chardet if available."""
    try:
        if isinstance(file_content, bytes):
            sample = file_content[:10000]  # First 10KB
        elif hasattr(file_content, 'read'):
            pos = file_content.tell()
            file_content.seek(0)
            sample = file_content.read(10000)
            file_content.seek(pos)
        else:
            sample = file_content[:10000].encode('utf-8', errors='ignore')
        
        if HAS_CHARDET:
            result = chardet.detect(sample)
            if result and result['confidence'] > 0.7:
                return result['encoding']
        
        # Fallback: try common encodings
        for enc in ['utf-8', 'latin-1', 'windows-1252']:
            try:
                sample.decode(enc)
                return enc
            except (UnicodeDecodeError, AttributeError):
                continue
        
        return 'utf-8'  # Default to UTF-8
    except Exception:
        return 'utf-8'  # Default to UTF-8 on error

# Load data
def load_data(file, delimiter=None, encoding=None, has_header=True):
    """Load CSV file into DataFrame with enhanced options."""
    detected_encoding = None
    detected_delimiter = None
    
    try:
        # Read file content for detection if needed
        if delimiter is None or encoding is None:
            if isinstance(file, str):
                # File path
                with open(file, 'rb') as f:
                    file_bytes = f.read()
                    file_content = file_bytes
            else:
                # File upload object
                pos = file.tell()
                file.seek(0)
                file_bytes = file.read()
                file_content = file_bytes
                file.seek(pos)
        
        # Auto-detect encoding if needed
        if encoding is None:
            detected_encoding = detect_encoding(file_content)
            encoding = detected_encoding
        
        # Auto-detect delimiter if needed
        if delimiter is None:
            detected_delimiter = detect_delimiter(file_content, encoding)
            delimiter = detected_delimiter
        
        # Prepare read_csv parameters
        read_params = {
            'sep': delimiter,
            'encoding': encoding,
            'header': 0 if has_header else None,
            'engine': 'python' if delimiter == ' ' else 'c'  # Use Python engine for space delimiter
        }
        
        # Add bad lines handling if supported (pandas >= 1.3.0)
        try:
            import inspect
            sig = inspect.signature(pd.read_csv)
            if 'on_bad_lines' in sig.parameters:
                read_params['on_bad_lines'] = 'skip'
        except (AttributeError, TypeError):
            # Older pandas version, skip this parameter
            pass
        
        # Load the CSV
        if isinstance(file, str):
            df = pd.read_csv(file, **read_params)
        else:
            # Reset file pointer for file upload object
            file.seek(0)
            df = pd.read_csv(file, **read_params)
        
        # If no header, create generic column names
        if not has_header:
            # Check if columns look like default integer indices
            try:
                if all(isinstance(col, (int, float)) or (isinstance(col, str) and col.isdigit()) for col in df.columns):
                    df.columns = [f'Column_{i+1}' for i in range(len(df.columns))]
            except Exception:
                # If check fails, still rename columns
                df.columns = [f'Column_{i+1}' for i in range(len(df.columns))]
        
        return df, None, detected_delimiter, detected_encoding
        
    except UnicodeDecodeError as e:
        # Try with different encoding
        try:
            if encoding != 'latin-1':
                return load_data(file, delimiter=delimiter, encoding='latin-1', has_header=has_header)
            else:
                return None, f"Encoding error: {str(e)}. Try selecting a different encoding.", None, None
        except Exception as e2:
            return None, f"Encoding error: {str(e)}. Also failed with latin-1: {str(e2)}", None, None
    except Exception as e:
        return None, str(e), None, None

# Main content area
if uploaded_file is not None or use_example:
    # Load data
    if use_example:
        example_path = Path(__file__).parent / "example_data.csv"
        if example_path.exists():
            df, error, detected_delimiter, detected_encoding = load_data(
                str(example_path),
                delimiter=None,
                encoding=None,
                has_header=True
            )
        else:
            st.error("Example data file not found. Please upload a CSV file.")
            st.stop()
    else:
        df, error, detected_delimiter, detected_encoding = load_data(
            uploaded_file,
            delimiter=delimiter,
            encoding=encoding,
            has_header=has_header
        )
    
    if error:
        st.error(f"Error loading file: {error}")
        st.info("💡 **Tip**: Try adjusting the delimiter, encoding, or header settings in the sidebar.")
        st.stop()
    
    if df is None or df.empty:
        st.warning("The file appears to be empty.")
        st.stop()
    
    # Show detected settings if auto-detection was used
    if uploaded_file is not None and not use_example:
        if delimiter is None or encoding is None:
            info_cols = []
            if delimiter is None and detected_delimiter:
                info_cols.append(f"**Delimiter**: `{repr(detected_delimiter)}`")
            if encoding is None and detected_encoding:
                info_cols.append(f"**Encoding**: `{detected_encoding}`")
            
            if info_cols:
                st.info("🔍 **Auto-detected settings**: " + " | ".join(info_cols))
    
    # Display data info
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Rows", f"{len(df):,}")
    with col2:
        st.metric("Columns", len(df.columns))
    with col3:
        st.metric("Missing Values", df.isnull().sum().sum())
    with col4:
        st.metric("Memory Usage", f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB")
    
    st.divider()
    
    # Raw data section
    if show_raw_data:
        st.header("📋 Raw Data")
        st.dataframe(df, use_container_width=True, height=400)
        st.divider()
    
    # Statistics section
    if show_statistics:
        st.header("📈 Statistics")
        
        tab1, tab2, tab3 = st.tabs(["Summary", "Data Types", "Missing Values"])
        
        with tab1:
            st.subheader("Numerical Summary")
            st.dataframe(df.describe(), use_container_width=True)
        
        with tab2:
            st.subheader("Column Data Types")
            dtype_df = pd.DataFrame({
                'Column': df.columns,
                'Data Type': df.dtypes.astype(str),
                'Non-Null Count': df.count().values,
                'Null Count': df.isnull().sum().values
            })
            st.dataframe(dtype_df, use_container_width=True)
        
        with tab3:
            st.subheader("Missing Values Analysis")
            missing = df.isnull().sum()
            missing = missing[missing > 0].sort_values(ascending=False)
            if len(missing) > 0:
                missing_df = pd.DataFrame({
                    'Column': missing.index,
                    'Missing Count': missing.values,
                    'Percentage': (missing.values / len(df) * 100).round(2)
                })
                st.dataframe(missing_df, use_container_width=True)
                
                # Bar chart of missing values
                fig = px.bar(
                    missing_df,
                    x='Column',
                    y='Missing Count',
                    title='Missing Values by Column',
                    color='Missing Count',
                    color_continuous_scale='Reds'
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.success("✅ No missing values found!")
        
        st.divider()
    
    # Visualizations section
    if show_visualizations:
        st.header("📊 Visualizations")
        
        # Get column types
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        # Visualization tabs
        viz_tabs = []
        if len(numeric_cols) > 0:
            viz_tabs.append("Numerical")
        if len(categorical_cols) > 0:
            viz_tabs.append("Categorical")
        if len(numeric_cols) > 1:
            viz_tabs.append("Correlations")
        if len(numeric_cols) > 0 and len(categorical_cols) > 0:
            viz_tabs.append("Mixed")
        
        tabs = st.tabs(viz_tabs)
        
        tab_idx = 0
        
        # Numerical visualizations
        if len(numeric_cols) > 0 and "Numerical" in viz_tabs:
            with tabs[tab_idx]:
                st.subheader("Numerical Data Visualizations")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    selected_col = st.selectbox("Select column for distribution", numeric_cols, key="dist_col")
                    bins = st.slider("Number of bins", 10, 100, 30, key="dist_bins")
                
                with col2:
                    chart_type = st.selectbox(
                        "Chart type",
                        ["Histogram", "Box Plot", "Violin Plot", "Density Plot"],
                        key="num_chart_type"
                    )
                
                if chart_type == "Histogram":
                    fig = px.histogram(df, x=selected_col, nbins=bins, title=f'Distribution of {selected_col}')
                elif chart_type == "Box Plot":
                    fig = px.box(df, y=selected_col, title=f'Box Plot of {selected_col}')
                elif chart_type == "Violin Plot":
                    fig = px.violin(df, y=selected_col, title=f'Violin Plot of {selected_col}')
                else:  # Density Plot
                    fig = px.histogram(df, x=selected_col, nbins=bins, histnorm='probability density',
                                      title=f'Density Plot of {selected_col}')
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Scatter plot if multiple numeric columns
                if len(numeric_cols) > 1:
                    st.subheader("Scatter Plot")
                    col_x = st.selectbox("X-axis", numeric_cols, key="scatter_x")
                    col_y = st.selectbox("Y-axis", numeric_cols, key="scatter_y")
                    
                    if len(categorical_cols) > 0:
                        color_col = st.selectbox("Color by (optional)", [None] + categorical_cols, key="scatter_color")
                    else:
                        color_col = None
                    
                    fig_scatter = px.scatter(
                        df,
                        x=col_x,
                        y=col_y,
                        color=color_col,
                        title=f'{col_y} vs {col_x}',
                        hover_data=df.columns.tolist()
                    )
                    st.plotly_chart(fig_scatter, use_container_width=True)
            
            tab_idx += 1
        
        # Categorical visualizations
        if len(categorical_cols) > 0 and "Categorical" in viz_tabs:
            with tabs[tab_idx]:
                st.subheader("Categorical Data Visualizations")
                
                selected_cat_col = st.selectbox("Select categorical column", categorical_cols, key="cat_col")
                
                # Value counts
                value_counts = df[selected_cat_col].value_counts()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    chart_type_cat = st.selectbox(
                        "Chart type",
                        ["Bar Chart", "Pie Chart", "Treemap"],
                        key="cat_chart_type"
                    )
                
                with col2:
                    max_categories = st.slider("Max categories to show", 5, 50, min(20, len(value_counts)), key="max_cat")
                
                value_counts_filtered = value_counts.head(max_categories)
                
                if chart_type_cat == "Bar Chart":
                    fig = px.bar(
                        x=value_counts_filtered.index,
                        y=value_counts_filtered.values,
                        title=f'Count of {selected_cat_col}',
                        labels={'x': selected_cat_col, 'y': 'Count'}
                    )
                    fig.update_xaxes(tickangle=45)
                elif chart_type_cat == "Pie Chart":
                    fig = px.pie(
                        values=value_counts_filtered.values,
                        names=value_counts_filtered.index,
                        title=f'Distribution of {selected_cat_col}'
                    )
                else:  # Treemap
                    fig = px.treemap(
                        values=value_counts_filtered.values,
                        names=value_counts_filtered.index,
                        title=f'Treemap of {selected_cat_col}'
                    )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Show value counts table
                st.subheader("Value Counts")
                st.dataframe(
                    pd.DataFrame({
                        selected_cat_col: value_counts_filtered.index,
                        'Count': value_counts_filtered.values,
                        'Percentage': (value_counts_filtered.values / len(df) * 100).round(2)
                    }),
                    use_container_width=True
                )
            
            tab_idx += 1
        
        # Correlation heatmap
        if len(numeric_cols) > 1 and "Correlations" in viz_tabs:
            with tabs[tab_idx]:
                st.subheader("Correlation Analysis")
                
                corr_matrix = df[numeric_cols].corr()
                
                fig = px.imshow(
                    corr_matrix,
                    text_auto=True,
                    aspect="auto",
                    title="Correlation Heatmap",
                    color_continuous_scale="RdBu",
                    color_continuous_midpoint=0
                )
                st.plotly_chart(fig, use_container_width=True)
                
                # Correlation table
                st.subheader("Correlation Matrix")
                st.dataframe(corr_matrix, use_container_width=True)
            
            tab_idx += 1
        
        # Mixed visualizations
        if len(numeric_cols) > 0 and len(categorical_cols) > 0 and "Mixed" in viz_tabs:
            with tabs[tab_idx]:
                st.subheader("Categorical vs Numerical Analysis")
                
                cat_col = st.selectbox("Categorical column", categorical_cols, key="mixed_cat")
                num_col = st.selectbox("Numerical column", numeric_cols, key="mixed_num")
                
                chart_type_mixed = st.selectbox(
                    "Chart type",
                    ["Box Plot", "Violin Plot", "Bar Chart (Mean)", "Strip Plot"],
                    key="mixed_chart"
                )
                
                if chart_type_mixed == "Box Plot":
                    fig = px.box(df, x=cat_col, y=num_col, title=f'{num_col} by {cat_col}')
                elif chart_type_mixed == "Violin Plot":
                    fig = px.violin(df, x=cat_col, y=num_col, title=f'{num_col} by {cat_col}')
                elif chart_type_mixed == "Bar Chart (Mean)":
                    mean_data = df.groupby(cat_col)[num_col].mean().sort_values(ascending=False)
                    fig = px.bar(
                        x=mean_data.index,
                        y=mean_data.values,
                        title=f'Mean {num_col} by {cat_col}',
                        labels={'x': cat_col, 'y': f'Mean {num_col}'}
                    )
                    fig.update_xaxes(tickangle=45)
                else:  # Strip Plot
                    fig = px.strip(df, x=cat_col, y=num_col, title=f'{num_col} by {cat_col}')
                
                st.plotly_chart(fig, use_container_width=True)
    
    # Export section
    st.divider()
    st.header("💾 Export")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Export filtered data as CSV
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name="filtered_data.csv",
            mime="text/csv"
        )
    
    with col2:
        # Export statistics
        stats_csv = df.describe().to_csv().encode('utf-8')
        st.download_button(
            label="📊 Download Statistics",
            data=stats_csv,
            file_name="statistics.csv",
            mime="text/csv"
        )

else:
    # Welcome screen
    st.info("👈 Please upload a CSV file using the sidebar, or check 'Use example data' to explore with sample data.")
    
    # Show example of what the dashboard can do
    st.markdown("""
    ### 🎯 Features:
    - **📋 Data Exploration**: View raw data with interactive tables
    - **📈 Statistics**: Comprehensive statistical analysis
    - **📊 Visualizations**: 
        - Histograms, box plots, scatter plots
        - Bar charts, pie charts, treemaps
        - Correlation heatmaps
        - Categorical vs numerical analysis
    - **💾 Export**: Download filtered data and statistics
    - **🔄 Interactive**: All charts are interactive and zoomable
    
    ### 🚀 Getting Started:
    1. Upload your CSV file using the sidebar
    2. Explore the data in different tabs
    3. Customize visualizations using the controls
    4. Export your results
    """)

