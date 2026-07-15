# ML Engineering Technical Assessment

This project is a simple batch processing pipeline built as part of an ML Engineering technical assessment. It demonstrates configuration management, data validation, reproducible execution, logging, metrics generation, and Docker-based deployment.

---

## Project Structure

```
mltask/
│── run.py
│── config.yaml
│── data.csv
│── requirements.txt
│── Dockerfile
│── README.md
│── metrics.json
└── run.log
```

---

## Features

- Loads configuration from a YAML file
- Validates configuration and input dataset
- Computes rolling mean on the `close` column
- Generates a binary trading signal
- Produces execution metrics in JSON format
- Logs all processing steps
- Supports Docker deployment
- Reproducible execution using a fixed random seed

---

## Requirements

- Python 3.9+
- Docker (optional)

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Locally

Execute the program using:

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Docker

### Build the Docker Image

```bash
docker build -t mlops-task .
```

### Run the Container

```bash
docker run --rm mlops-task
```

---

## Configuration

The configuration is stored in `config.yaml`.

Example:

```yaml
seed: 42
window: 5
version: "v1"
```

| Parameter | Description |
|-----------|-------------|
| seed | Random seed for reproducibility |
| window | Rolling window size |
| version | Pipeline version |

---

## Input Dataset

The input CSV should contain OHLCV market data.

Required column:

- `close`

Example:

| open | high | low | close | volume |
|------|------|-----|-------|--------|
|100|105|99|101|500|

---

## Processing Workflow

The pipeline performs the following steps:

1. Load and validate configuration.
2. Set the random seed.
3. Load and validate the CSV dataset.
4. Compute rolling mean on the `close` column.
5. Generate a binary signal:
   - **1** if `close > rolling_mean`
   - **0** otherwise
6. Calculate execution metrics.
7. Save metrics as JSON.
8. Log the execution process.

---

## Output

### metrics.json

Example:

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4990,
    "latency_ms": 127,
    "seed": 42,
    "status": "success"
}
```

If an error occurs:

```json
{
    "version": "v1",
    "status": "error",
    "error_message": "Description of the error"
}
```

---

## Logging

Execution logs are stored in:

```
run.log
```

The log includes:

- Job start
- Configuration details
- Dataset loading
- Rolling mean computation
- Signal generation
- Metrics summary
- Job completion
- Errors and exceptions (if any)

---

## Technologies Used

- Python
- Pandas
- NumPy
- PyYAML
- Docker
- Logging

---

## Author

**Yash Singh**

ML Engineering Technical Assessment