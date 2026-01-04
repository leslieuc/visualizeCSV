# visualizeCSV

A Python tool for visualizing CSV data with interactive charts and graphs.

## Features

- Load and parse CSV files
- Generate various chart types (bar, line, scatter, histogram, etc.)
- Interactive visualizations
- Export charts as images

## Installation

### Step 1: Install Python venv (if not already installed)

On Debian/Ubuntu systems, you may need to install the `python3-venv` package:

```bash
sudo apt install python3-venv
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

### Step 3: Activate the virtual environment

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

After activating the virtual environment:

```bash
python visualize_csv.py <path_to_csv_file>
```

Or with options:

```bash
# Display info only (no visualizations)
python visualize_csv.py data.csv --info-only

# Specify custom output directory
python visualize_csv.py data.csv --output my_charts
```

### Quick Setup Script

Alternatively, you can use the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

This will automatically create the virtual environment and install dependencies.

## Interactive Dashboard

The project includes two dashboard options:

### Option 1: Streamlit Dashboard (Recommended) ⭐

Easy-to-use, modern web interface:

```bash
streamlit run dashboard_streamlit.py
```

Features:
- 📁 Drag-and-drop CSV file upload
- 🔍 **Enhanced CSV Support**: Auto-detects delimiters and encodings
  - Supports multiple delimiters: comma, semicolon, tab, pipe, space
  - Supports various encodings: UTF-8, Latin-1, Windows-1252, and more
  - Manual override options for custom CSV formats
  - Handles files with or without headers
- 📊 Interactive Plotly charts
- 📈 Statistical analysis
- 🔍 Data exploration tools
- 💾 Export capabilities

### Option 2: Dash Dashboard

More customizable, professional dashboard:

```bash
python dashboard_dash.py
```

Then open: http://127.0.0.1:8050

### Comparison: Grafana vs Streamlit/Dash

| Feature | Grafana | Streamlit/Dash |
|---------|---------|----------------|
| **Best for** | Time-series monitoring | Data exploration & analysis |
| **Setup complexity** | High (needs data source) | Low (just run script) |
| **CSV support** | Requires database/API | Native support |
| **Interactivity** | Excellent for dashboards | Excellent for exploration |
| **Learning curve** | Steeper | Easier |
| **Use case** | Production monitoring | Ad-hoc analysis, prototyping |

**Recommendation**: Use **Streamlit** for CSV visualization. Grafana is better suited for real-time monitoring dashboards with time-series data.

## Requirements

- Python 3.8+
- pandas
- matplotlib
- seaborn
- plotly (for interactive charts)
- streamlit (for web dashboard)
- dash (alternative dashboard option)
- chardet (for encoding detection)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

