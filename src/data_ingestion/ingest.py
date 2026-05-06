import yfinance as yf
import pandas as pd
import os
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_nse_data(symbol="RELIANCE.NS", period="5y"):
    """Fetch historical stock data from NSE via Yahoo Finance."""
    logger.info(f"Fetching data for {symbol}...")
    try:
        stock = yf.Ticker(symbol)
        df = stock.history(period=period)
        if df.empty:
            raise ValueError(f"No data found for {symbol}")
        
        output_path = "data/raw_data.csv"
        os.makedirs("data", exist_ok=True)
        df.to_csv(output_path)
        logger.info(f"Data saved to {output_path}")
        return output_path
    except Exception as e:
        logger.error(f"Error fetching data: {e}")
        raise

if __name__ == "__main__":
    fetch_nse_data()
