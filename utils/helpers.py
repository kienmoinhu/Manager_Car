import pandas as pd
import os
from datetime import datetime
from dateutil.relativedelta import relativedelta

DATA_DIR = "data"
VEHICLES_PATH = f"{DATA_DIR}/vehicles.csv"
CUSTOMERS_PATH = f"{DATA_DIR}/customers.csv"
SALES_PATH = f"{DATA_DIR}/sales.csv"

def init_csv():
    os.makedirs(DATA_DIR, exist_ok=True)
    # Tạo file nếu chưa có (bạn có thể copy headers từ CSV mẫu trước đó)

def read_df(path):
    if not os.path.exists(path):
        return pd.DataFrame()
    return pd.read_csv(path)

def save_df(df, path):
    df.to_csv(path, index=False)

def calculate_age(birth_date_str):
    try:
        birth = datetime.strptime(birth_date_str, '%Y-%m-%d').date()
        today = datetime.now().date()
        return relativedelta(today, birth).years
    except:
        return 0