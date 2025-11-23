# ✈️ Airport Taxi Time Prediction

Machine learning case study for predicting aircraft taxi times at Manchester International Airport (MAN).

## Current Status

**Implemented:**
- Basic project structure with placeholder implementations
- Hydra configuration management for PCA
- Dependencies set up in pyproject.toml

**TODO:**
- Collect/select and preprocess data to generate `features.csv`
- Implement PCA logic
- Implement Neural Network model
- Implement Linear Regression model
- Implement ANFIS model (Python alternative)
- Model comparison and evaluation

## Development Environment

This project uses:
- **[devenv](https://devenv.sh/)** for reproducible development environments
- **[uv](https://docs.astral.sh/uv/)** for fast Python package management

## Configuration

This project uses [Hydra](https://hydra.cc/docs/intro/) for configuration management. Configuration files are in the `config/` directory.

## Usage

```bash
cd src
python PCA_gX.py
```

Override configuration values:
```bash
python PCA_gX.py data.input_path=my_features.csv pca.variance_threshold=0.90
```
