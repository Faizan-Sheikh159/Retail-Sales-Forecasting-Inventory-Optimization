import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:
    """
    Load the retail sales dataset from CSV.
    """
    df = pd.read_csv(file_path)
    return df