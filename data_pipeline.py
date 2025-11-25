import yfinance as yf
from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

#helper function to set up x labels
def set_xlabels(df:pd.DataFrame)->pd.DataFrame:
    df["return_1d"] = df["Close"].pct_change(1)
    df["return_5d"] = df["Close"].pct_change(5)
    df["return_10d"] = df["Close"].pct_change(10)
    df["avg_return_5d"] = df["return_1d"].rolling(window=5).mean()
    df["vol_5d"] = df["return_1d"].rolling(window=5).std()
    return df

#helper function to set y labels
def set_ylabels(df:pd.DataFrame, threshold:float=0.02)->pd.DataFrame:
    tommorrow_price = df["Close"].shift(-1)
    df["target"] = (tommorrow_price > df["Close"]).astype(int)
    df = df.dropna()
    return df

#set file paths
def get_data_filepath(ticker:str,start:str,end:str)->Path:
    filename = f"{ticker}_{start}_{end}_features.csv"
    return DATA_DIR / filename

#download data and process
def download_and_process_data(ticker:str, start:str, end:str)->pd.DataFrame:
    csv_path = get_data_filepath(ticker,start,end)
    if csv_path.exists():
        print("do you wanr to use cached dataset? yes y / no n : ", end="")
        choice = input().strip().lower()
        if choice == 'y':
            df = pd.read_csv(csv_path, parse_dates=[0], index_col=0)
            return df
        elif choice == 'n':
            print(f"[data_pipeline] Re-downloading dataset for {ticker}...")
            pass
    df = yf.download(ticker, start=start, end=end,interval="1d")
    if df is None or df.empty:
        raise ValueError(f"No data found for ticker {ticker} between {start} and {end}.")   
    df = set_xlabels(df)
    df = set_ylabels(df)
    df.to_csv(csv_path)
    print(f"[data_pipeline] Saved processed dataset to {csv_path}")
    return df
