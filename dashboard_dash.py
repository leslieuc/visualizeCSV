#!/usr/bin/env python3
"""
Dash Dashboard for CSV Visualization (Alternative to Streamlit)

A more customizable dashboard using Dash and Plotly.
Run with: python dashboard_dash.py
"""

from dash import Dash, dcc, html, Input, Output, dash_table, State
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import base64
import io

# Initialize Dash app
app = Dash(__name__)
app.title = "CSV Visualizer"

# App layout
app.layout = html.Div([
    html.H1("📊 CSV Data Visualizer", style={'textAlign': 'center', 'color': '#1f77b4', 'marginBottom': '30px'}),
    
    html.Div([
        dcc.Upload(
            id='upload-data',
            children=html.Div([
                '📁 Drag and Drop or ',
                html.A('Select CSV File')
            ]),
            style={
                'width': '100%',
                'height': '60px',
                'lineHeight': '60px',
                'borderWidth': '1px',
                'borderStyle': 'dashed',
                'borderRadius': '5px',
                'textAlign': 'center',
                'margin': '10px',
                'cursor': 'pointer'
            },
            multiple=False
        ),
        html.Div(id='output-data-upload'),
    ]),
    
    html.Div(id='dashboard-content')
])

def parse_contents(contents, filename):
    """Parse uploaded CSV file."""
    content_type, content_string = contents.split(',')
    decoded = base64.b64decode(content_string)
    df = pd.read_csv(io.StringIO(decoded.decode('utf-8')))
    return df

@app.callback(
    Output('output-data-upload', 'children'),
    Input('upload-data', 'contents'),
    State('upload-data', 'filename'),
    prevent_initial_call=True
)
def update_output(contents, filename):
    if contents is not None:
        try:
            df = parse_contents(contents, filename)
            
            numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
            categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            
            return html.Div([
                html.H5(f'📄 File: {filename}'),
                html.H6(f'📊 Shape: {df.shape[0]:,} rows × {df.shape[1]} columns'),
                html.Hr(),
                
                html.H4("Data Preview"),
                dash_table.DataTable(
                    data=df.head(100).to_dict('records'),
                    columns=[{'name': i, 'id': i} for i in df.columns],
                    page_size=10,
                    style_table={'overflowX': 'auto'},
                    style_cell={'textAlign': 'left', 'padding': '10px'},
                    style_header={'backgroundColor': '#1f77b4', 'color': 'white', 'fontWeight': 'bold'}
                ),
                
                html.Hr(),
                html.H4("Quick Statistics"),
                html.Div([
                    html.Div([
                        html.Strong("Numeric columns: "),
                        html.Span(f"{len(numeric_cols)}")
                    ], style={'margin': '10px'}),
                    html.Div([
                        html.Strong("Categorical columns: "),
                        html.Span(f"{len(categorical_cols)}")
                    ], style={'margin': '10px'}),
                    html.Div([
                        html.Strong("Missing values: "),
                        html.Span(f"{df.isnull().sum().sum()}")
                    ], style={'margin': '10px'}),
                ]),
                
                html.Hr(),
                html.H4("Summary Statistics"),
                dash_table.DataTable(
                    data=df.describe().reset_index().to_dict('records'),
                    columns=[{'name': i, 'id': i} for i in df.describe().reset_index().columns],
                    style_table={'overflowX': 'auto'},
                    style_cell={'textAlign': 'left', 'padding': '10px'},
                    style_header={'backgroundColor': '#2ca02c', 'color': 'white', 'fontWeight': 'bold'}
                ),
            ])
        except Exception as e:
            return html.Div([
                html.H5("❌ Error processing file"),
                html.P(str(e))
            ])

if __name__ == '__main__':
    print("🚀 Starting Dash server...")
    print("📊 Open your browser to http://127.0.0.1:8050")
    app.run_server(debug=True, port=8050)

