import os
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def setup_plotting_style():
    """
    Sets default styles for clean, premium-looking figures.
    """
    plt.rcParams.update({
        'figure.figsize': (10, 6.5),
        'figure.dpi': 150,
        'font.size': 11,
        'axes.titlesize': 14,
        'axes.labelsize': 12,
        'figure.facecolor': 'white',
        'axes.facecolor': '#fafafa',
        'axes.grid': True,
        'grid.alpha': 0.3,
    })
    sns.set_style("whitegrid")

def plot_regional_population(df: pd.DataFrame, output_path: str):
    """
    Generates a bar chart showing the total population of each region and saves it.
    """
    setup_plotting_style()
    
    # Calculate sum of population per region
    regional_data = df.groupby("region")["populacja"].sum().reset_index()
    # Remove NaN regions if any
    regional_data = regional_data.dropna(subset=["region"])
    # Sort descending
    regional_data = regional_data.sort_values(by="populacja", ascending=False)
    
    fig, ax = plt.subplots(figsize=(10, 6.5))
    
    colors = sns.color_palette("muted", len(regional_data))
    
    sns.barplot(
        data=regional_data,
        x="region",
        y="populacja",
        palette=colors,
        edgecolor="grey",
        linewidth=0.5,
        ax=ax
    )
    
    ax.set_title("Łączna populacja według regionów świata", fontweight='bold', pad=15)
    ax.set_xlabel("Region geograficzny")
    ax.set_ylabel("Populacja")
    
    # Helper to format numbers in billions (mld) or millions (mln)
    def population_formatter(x, pos):
        if x >= 1e9:
            return f'{x*1e-9:.2f} mld'.replace('.', ',')
        elif x >= 1e6:
            return f'{x*1e-6:.0f} mln'
        return str(int(x))
        
    ax.get_yaxis().set_major_formatter(
        matplotlib.ticker.FuncFormatter(population_formatter)
    )
    
    # Annotate bars with exact values
    for p in ax.patches:
        height = p.get_height()
        if height > 0:
            formatted_val = population_formatter(height, None)
            ax.annotate(
                formatted_val,
                (p.get_x() + p.get_width() / 2., height),
                ha='center', va='center',
                xytext=(0, 8),
                textcoords='offset points',
                fontweight='bold',
                fontsize=10
            )
            
    plt.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, dpi=150, bbox_inches='tight')
    plt.close()
