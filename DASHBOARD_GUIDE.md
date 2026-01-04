# 📊 Dashboard Guide

## Quick Start

After setting up your virtual environment and installing dependencies:

### Streamlit Dashboard (Recommended) ⭐

```bash
# Activate virtual environment
source venv/bin/activate

# Run Streamlit dashboard
streamlit run dashboard_streamlit.py
```

The dashboard will automatically open in your browser at `http://localhost:8501`

**Features:**
- ✅ Drag-and-drop CSV file upload
- ✅ Interactive Plotly charts (zoom, pan, hover)
- ✅ Multiple visualization types
- ✅ Statistical analysis
- ✅ Data export capabilities
- ✅ Clean, modern UI

### Dash Dashboard (Alternative)

```bash
# Activate virtual environment
source venv/bin/activate

# Run Dash dashboard
python dashboard_dash.py
```

Then open your browser to `http://127.0.0.1:8050`

**Features:**
- ✅ More customizable
- ✅ Professional look
- ✅ Better for complex layouts
- ⚠️ Requires more code for features

## Comparison: Grafana vs Streamlit/Dash

### When to use Grafana:
- ✅ Real-time monitoring dashboards
- ✅ Time-series data visualization
- ✅ Multiple data sources (databases, APIs)
- ✅ Production monitoring systems
- ✅ Team collaboration with alerts

### When to use Streamlit/Dash:
- ✅ CSV file analysis
- ✅ Ad-hoc data exploration
- ✅ Quick prototyping
- ✅ One-off analysis tasks
- ✅ Interactive data exploration
- ✅ No database setup needed

## Recommendation

**For CSV visualization: Use Streamlit** 🎯

- Easier to set up (just run one command)
- Native CSV support
- Perfect for data exploration
- Great for prototyping
- No infrastructure needed

**Grafana is better for:**
- Production monitoring dashboards
- Time-series data
- When you need alerts and notifications
- When data comes from databases/APIs

## Example Workflow

1. **Start the dashboard:**
   ```bash
   streamlit run dashboard_streamlit.py
   ```

2. **Upload your CSV file** using the sidebar

3. **Explore the data:**
   - View raw data
   - Check statistics
   - Create visualizations
   - Analyze correlations

4. **Export results:**
   - Download filtered data
   - Save statistics
   - Export charts (right-click → Save image)

## Tips

- Use the sidebar to toggle sections on/off
- All charts are interactive - try zooming and hovering!
- Use the example data checkbox to test without uploading
- Charts automatically adjust to your data types

