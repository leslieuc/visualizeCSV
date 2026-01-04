#!/usr/bin/env python3
"""
CSV Visualization Tool

A command-line tool to visualize CSV data with various chart types.
"""

import argparse
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


def load_csv(file_path: str) -> pd.DataFrame:
    """Load CSV file into a pandas DataFrame."""
    try:
        df = pd.read_csv(file_path)
        print(f"✓ Loaded CSV file: {file_path}")
        print(f"  Shape: {df.shape[0]} rows × {df.shape[1]} columns")
        return df
    except FileNotFoundError:
        print(f"✗ Error: File '{file_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error loading CSV: {e}")
        sys.exit(1)


def display_dataframe_info(df: pd.DataFrame):
    """Display basic information about the DataFrame."""
    print("\n" + "="*60)
    print("DataFrame Information")
    print("="*60)
    print(f"\nColumns: {', '.join(df.columns.tolist())}")
    print(f"\nData types:")
    print(df.dtypes)
    print(f"\nFirst few rows:")
    print(df.head())
    print(f"\nSummary statistics:")
    print(df.describe())


def create_visualizations(df: pd.DataFrame, output_dir: str = "output"):
    """Create various visualizations from the DataFrame."""
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    # Set style
    sns.set_style("whitegrid")
    plt.rcParams['figure.figsize'] = (12, 6)
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    print(f"\n{'='*60}")
    print("Creating Visualizations")
    print(f"{'='*60}")
    
    # 1. Correlation heatmap (if multiple numeric columns)
    if len(numeric_cols) > 1:
        print("\n1. Creating correlation heatmap...")
        plt.figure(figsize=(10, 8))
        correlation_matrix = df[numeric_cols].corr()
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=1, cbar_kws={"shrink": 0.8})
        plt.title('Correlation Heatmap', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig(output_path / 'correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"   ✓ Saved: {output_path / 'correlation_heatmap.png'}")
    
    # 2. Distribution plots for numeric columns
    if numeric_cols:
        print("\n2. Creating distribution plots...")
        n_cols = min(3, len(numeric_cols))
        n_rows = (len(numeric_cols) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
        
        for idx, col in enumerate(numeric_cols):
            if idx < len(axes):
                df[col].hist(bins=30, ax=axes[idx], edgecolor='black')
                axes[idx].set_title(f'Distribution of {col}', fontweight='bold')
                axes[idx].set_xlabel(col)
                axes[idx].set_ylabel('Frequency')
        
        # Hide extra subplots
        for idx in range(len(numeric_cols), len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        plt.savefig(output_path / 'distributions.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"   ✓ Saved: {output_path / 'distributions.png'}")
    
    # 3. Box plots for numeric columns
    if numeric_cols:
        print("\n3. Creating box plots...")
        n_cols = min(3, len(numeric_cols))
        n_rows = (len(numeric_cols) + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if len(numeric_cols) > 1 else [axes]
        
        for idx, col in enumerate(numeric_cols):
            if idx < len(axes):
                df.boxplot(column=col, ax=axes[idx])
                axes[idx].set_title(f'Box Plot of {col}', fontweight='bold')
        
        # Hide extra subplots
        for idx in range(len(numeric_cols), len(axes)):
            axes[idx].set_visible(False)
        
        plt.tight_layout()
        plt.savefig(output_path / 'box_plots.png', dpi=300, bbox_inches='tight')
        plt.close()
        print(f"   ✓ Saved: {output_path / 'box_plots.png'}")
    
    # 4. Count plots for categorical columns
    if categorical_cols:
        print("\n4. Creating count plots for categorical data...")
        for col in categorical_cols[:5]:  # Limit to first 5 categorical columns
            unique_count = df[col].nunique()
            if unique_count <= 20:  # Only plot if reasonable number of categories
                plt.figure(figsize=(10, 6))
                value_counts = df[col].value_counts()
                sns.barplot(x=value_counts.index, y=value_counts.values)
                plt.title(f'Count of {col}', fontsize=14, fontweight='bold')
                plt.xlabel(col)
                plt.ylabel('Count')
                plt.xticks(rotation=45, ha='right')
                plt.tight_layout()
                safe_col_name = col.replace(' ', '_').replace('/', '_')
                plt.savefig(output_path / f'count_{safe_col_name}.png', dpi=300, bbox_inches='tight')
                plt.close()
                print(f"   ✓ Saved: {output_path / f'count_{safe_col_name}.png'}")
    
    print(f"\n{'='*60}")
    print(f"All visualizations saved to: {output_path.absolute()}")
    print(f"{'='*60}")


def main():
    """Main function to run the CSV visualization tool."""
    parser = argparse.ArgumentParser(
        description='Visualize CSV data with various chart types',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python visualize_csv.py data.csv
  python visualize_csv.py data.csv --output charts
  python visualize_csv.py data.csv --info-only
        """
    )
    parser.add_argument('csv_file', type=str, help='Path to the CSV file')
    parser.add_argument('--output', '-o', type=str, default='output',
                       help='Output directory for charts (default: output)')
    parser.add_argument('--info-only', action='store_true',
                       help='Only display DataFrame info, skip visualizations')
    
    args = parser.parse_args()
    
    # Load CSV
    df = load_csv(args.csv_file)
    
    # Display info
    display_dataframe_info(df)
    
    # Create visualizations (unless info-only)
    if not args.info_only:
        create_visualizations(df, args.output)
    else:
        print("\n(Skipping visualizations - info-only mode)")


if __name__ == '__main__':
    main()

