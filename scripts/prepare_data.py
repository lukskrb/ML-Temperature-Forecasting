import sys
from pathlib import Path

from src.preprocessing import preprocess


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"

RAW_PATH = DATA_DIR / "jena_climate_2009_2016.csv"
PROCESSED_PATH = DATA_DIR / "processed.csv"

def prepare_data():
    """Preprocess raw Jena Climate data and save it as data/processed.csv."""
    if not RAW_PATH.exists():
        print("You dont have the required data. Run: ")
        print("python -m scripts.download_data")
        sys.exit(1)

    df = preprocess(RAW_PATH)

    df.to_csv(PROCESSED_PATH)

    print(f"(rows, columns) = {df.shape}")
    print(f"First date: {df.index.min()}")
    print(f"Last date: {df.index.max()}")
    print(f"Rows with missing values: {df.isna().any(axis=1).sum()}")

    print(f"Saved processed data to {PROCESSED_PATH}")


if __name__ == "__main__":
    prepare_data()

