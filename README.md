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