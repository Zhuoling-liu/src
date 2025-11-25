import train_model as tm

if __name__ == "__main__":
    ticker = "^GSPC"
    start = "2020-01-01"
    end = "2025-01-01"
    tm.train_model(ticker, start, end)  
