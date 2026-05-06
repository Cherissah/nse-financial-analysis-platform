import pandas as pd
import numpy as np
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_features(input_path="data/raw_data.csv"):
    """Create technical indicators as features."""
    logger.info("Engineering features...")
    df = pd.read_csv(input_path, index_col=0, parse_dates=True)
    
    # Simple Moving Averages
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    df['SMA_50'] = df['Close'].rolling(window=50).mean()
    
    # Relative Strength Index (RSI)
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 140 - (100 / (1 + rs))
    
    # Target: Predict next day's price movement (1 for up, 0 for down)
    df['Target'] = (df['Close'].shift(-1) > df['Close']).astype(int)
    
    # Drop rows with NaN
    df.dropna(inplace=True)
    
    output_path = "data/processed_data.csv"
    df.to_csv(output_path)
    logger.info(f"Features saved to {output_path}")
    return output_path

if __name__ == "__main__":
    create_features()
