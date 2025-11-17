import pandas as pd
from IPython.display import display

def summarize_datasets(data: pd.DataFrame) -> None:
    """
    Generates an overview summary for a single pandas DataFrame.

    Parameters:
        df (pd.DataFrame): The DataFrame to summarize.

    Returns:
        None: Prints the overview summary.
    """
    overview = {
        'Rows': len(data),
        'Columns': data.shape[1],
        'Memory (MB)': round(data.memory_usage(deep=True).sum() / 1024**2, 2)
    }

    print("=" * 80)
    print("DATAFRAME OVERVIEW SUMMARY")
    print("=" * 80)

    overview_df = pd.DataFrame([overview])
    display(overview_df)

    print(f"\nTotal rows: {overview['Rows']:,}".replace(',', '.'))
    print(f"Total memory usage: {overview['Memory (MB)']:.2f} MB")
