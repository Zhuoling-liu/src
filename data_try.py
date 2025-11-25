# test_datapipeline.py

# ⚠️ 如果 data_pipeline.py 跟这个文件在同一层级：
from data_pipeline import *

# ⚠️ 如果你是放在 src/data_pipeline.py 下面，就用这行替换上面那行：
# from src.data_pipeline import load_or_build_dataset

def main():
    ticker = "AAPL"
    start = "2024-01-01"
    end = "2025-01-01"

    print(">>> Calling load_or_build_dataset ...")
    df = download_and_process_data(ticker, start, end)

    print("\n>>> Dataset loaded. Basic info:")
    print("Shape:", df.shape)              # 行数、列数
    print("Columns:", df.columns.tolist()) # 看看有没有你加的那些特征
    print("\nHead:")
    print(df.head())                       # 看前5行
    print("\nIndex name:", df.index.name)  # 应该是 'Date'

if __name__ == "__main__":
    main()
