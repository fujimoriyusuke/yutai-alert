import pandas as pd
import yfinance as yf

codes = pd.read_csv("rakuten_yutai_codes.csv")

for code in codes["コード"]:

    code = str(code)

    try:
        ticker = yf.Ticker(f"{code}.T")

        current = ticker.history(period="1d")["Close"].iloc[-1]

        print(code, current)

    except Exception as e:
        print(code, e)
