# ML-Temperature-Forecasting

Forecasting hourly air temperature 24 hours ahead from weather station data using LightGBM and LSTM.

## Environment setup
### Conda Virtual Env 
The file `environment.yml` contains the environment configuration, and `requirements.txt` lists the Python packages (with pinned versions) required to run the project.

One way to create the virtual environment is with the `conda` package manager. If you don't have conda installed, follow the instructions at this [link](https://docs.conda.io/projects/conda/en/stable/user-guide/install/index.html). Once conda is installed, run the following commands in a terminal from the project root to create and activate the environment:

```bash
conda env create -f environment.yml
conda activate TEMP-FC
```

To leave the environment, run:

```bash
conda deactivate
```

To update the environment after pulling new changes, run:

```bash
git pull
conda env update -f environment.yml --prune
```

### Alternative: pip and venv

If you don't use conda, you can create the environment with Python's built-in `venv` module. Python 3.11 is required.

```bash
python -m venv .venv
```

Activate the environment:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Then install the required packages:

```bash
pip install -r requirements.txt
```

To leave the environment, run `deactivate`.


## Data
The project uses the Jena Climate Dataset (2009 - 2016) which is a weather time series dataset recorded at the Weather Station of the Max Planck Institute for Biogeochemistry in Jena, Germany.

To download the required data, in the root directory run:

```bash
python -m scripts.download_data
```

The script downloads the dataset from [kaggle](https://www.kaggle.com/datasets/mnassrib/jena-climate) and saves it as `data/jena_climate_2009_2016.csv`. If the file already exists, the download is skipped.

## Data exploration

The notebook `notebooks/01_data_exploration.ipynb` explores the raw dataset: it checks for missing values, duplicates, time gaps and sensor faults, and summarizes the preprocessing decisions based on these findings.

To open it, make sure the data is downloaded (see [Data](#data)), activate the environment and run from the project root:

```bash
jupyter lab notebooks/01_data_exploration.ipynb
```

## Preprocessing

Clean the raw data and save it as `data/processed.csv`:

```
python -m scripts.prepare_data
```

The script runs the following steps (implemented in `src/preprocessing.py`):

1. removes duplicated timestamps and sorts the data by time,
2. masks two known sensor faults (pressure on 2011-06-06, wind on 2015-07-13) as missing values,
3. converts wind speed and direction into x/y vector components,
4. resamples the 10-minute measurements to hourly means,
5. linearly interpolates gaps of up to 3 hours; longer gaps (15 h and 73 h) are left as missing and the affected samples are skipped later,
6. adds cyclic time features (hour of day and day of year, encoded with sin/cos),
7. keeps data from 2009-01-01 to 2016-12-31.

The result has 70 128 hourly rows and 19 columns. Each step is shown and checked in `notebooks/02_preprocessing.ipynb`.

> Run all commands from the project root folder. Scripts are run as modules (`python -m ...`) so that they can import code from `src/`.