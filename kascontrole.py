import marimo

__generated_with__ = "0.23.13"
app = marimo.App(width="medium")


@app.cell
def _():
    # Force CPU usage for libraries that might try GPU
    import os
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
    os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

    # Your imports
    import pandas as pd
    import matplotlib.pyplot as plt
    from wigglystuff import ScatterWidget
    
    print(f"✅ Pandas version: {pd.__version__}")
    print("✅ VVE Toolbox ready!")
    return pd, plt, ScatterWidget


@app.cell
def _(pd):
    # Sample VVE data
    vve_data = {
        'Datum': ['2026-01-01', '2026-01-15', '2026-02-01', '2026-02-15'],
        'Omschrijving': ['Contributie', 'Onderhoud', 'Verzekering', 'Contributie'],
        'Bedrag': [5000, -1200, -450, 5000],
        'Rekening': ['Algemeen', 'Onderhoudsfonds', 'Verzekering', 'Algemeen']
    }
    df = pd.DataFrame(vve_data)
    df['Datum'] = pd.to_datetime(df['Datum'])
    
    print("\n📊 VVE Financial Summary")
    print(df.groupby('Rekening')['Bedrag'].sum())
    return df


@app.cell
def _(df, plt):
    # Plot
    plt.figure(figsize=(10, 6))
    df.groupby('Rekening')['Bedrag'].sum().plot(kind='bar', color=['green', 'red', 'blue'])
    plt.title('VVE Overzicht per Rekening', fontsize=14)
    plt.ylabel('Bedrag (€)', fontsize=12)
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    return


if __name__ == "__main__":
    app.run()