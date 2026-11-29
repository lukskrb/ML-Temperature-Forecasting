import pathlib
import urllib.request
from zipfile import ZipFile

DATA_URL = "https://www.kaggle.com/api/v1/datasets/download/mnassrib/jena-climate"

def download_data():
    root_dir = pathlib.Path(__file__).resolve().parent.parent

    if not root_dir.joinpath("data").exists():
        root_dir.joinpath("data").mkdir()
        print(f"Created data directory at {root_dir.joinpath('data')}")

    data_dir = root_dir.joinpath("data")

    if data_dir.joinpath("jena_climate_2009_2016.csv").exists():
        print("Data already exists.")
    else:
        print(f"Downloading data from {DATA_URL} ...")
        urllib.request.urlretrieve(DATA_URL, data_dir.joinpath("jena-climate.zip"))

        with ZipFile(data_dir.joinpath("jena-climate.zip")) as jena_zip:
            jena_zip.extractall(data_dir)

        # Removes the zip file
        data_dir.joinpath("jena-climate.zip").unlink()

        print()
        print("Data has been successfully downloaded to data directory.")

if __name__ == "__main__":
    download_data()