"""
ML Engineering Technical Assessment

Author: Yash Singh

This script loads a configuration file and market data,
computes a rolling mean and trading signal, generates
execution metrics, logs the execution, and supports
Docker-based deployment.
"""

import yaml
import numpy as np 
import argparse
import pandas as pd 
import time
import json
import logging


start_time = time.time()
parser = argparse.ArgumentParser()
parser.add_argument("--input", required=True)
parser.add_argument("--config", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--log-file", required=True)

agrs = parser.parse_args()

logging.basicConfig(
filename=agrs.log_file,
level=logging.INFO,
format="%(asctime)s - %(levelname)s - %(message)s"
)
config = {}

try:
    with  open(agrs.config, "r") as f:
        config = yaml.safe_load(f)
    required_fields = ["seed","window","version"]
    for f in required_fields:
        if f not in config:
            raise ValueError(f"Missing required Filed:{f}")
    np.random.seed(config["seed"])        
    print("config loaded Successfully")
    print(config)
    logging.info(f"Config Loaded: {config}")    

    try:
        df = pd.read_csv(agrs.input)
    except FileNotFoundError:
        raise FileNotFoundError(f"{agrs.input} not found.")    
    except pd.errors.EmptyDataError:
        raise ValueError("CSV file is empty.") 
    except pd.errors.ParserError:
        raise ValueError("invalid CSV")
    if df.empty:
        raise ValueError("Dataset is Empty")
    if "close" not in df.columns:
        raise ValueError("'close' column is missing")
    logging.info(f"Rows Loaded: {len(df)}")
    df["rolling_mean"] = (
    df["close"].rolling(window=config["window"]).mean()
    )  
    df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
    logging.info("Signal Generated")
    print(df[["close","rolling_mean","signal"]].head(10))

    rows_processed = len(df)
    signal_rate = df["signal"].mean()
    latency_ms = int((time.time() - start_time) * 1000)
    print("\n\nMetrics")
    print(f"Rows Processed : {rows_processed}")
    print(f"Signal Rate   : {signal_rate:.4f}")
    print(f"Latency (ms)  : {latency_ms}")

    metrics = {
    "version": config["version"],
    "rows_processed": rows_processed,
    "metric": "signal_rate",
    "value": round(signal_rate, 4),
    "latency_ms": latency_ms,
    "seed": config["seed"],
    "status": "success"
    }
    with open(agrs.output, "w") as f:
        json.dump(metrics, f, indent=4)
        print(json.dumps(metrics, indent=4))

except Exception as e:

    logging.exception(e)
    error_metrics = {
        "version": config.get("version", "unknown"),
        "status": "error",
        "error_message": str(e)
    }
    with open(agrs.output, "w") as f:
        json.dump(metrics, f, indent=4)

    logging.info(metrics)
    logging.info("========== JOB COMPLETED ==========")

    print(json.dumps(metrics, indent=4))