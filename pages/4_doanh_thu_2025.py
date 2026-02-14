import streamlit as st
import pandas as pd
import plotly.express as px
from utils.helpers import read_df, SALES_PATH, VEHICLES_PATH

st.title("Doanh Thu Năm 2025")

sales = read_df(SALES_PATH)
vehicles = read_df(VEHICLES_PATH)

# Join để lấy loaiXe
merged = pd.merge(sales, vehicles[['maXe', 'loaiXe']], on='maXe', how='left')
merged['ngayBan'] = pd.to_datetime(merged['ngayBan'])
merged_2025 = merged[merged['ngayBan'].dt.year == 2025].copy()
merged_2025['thang'] = merged_2025['ngayBan'].dt.month

# Group doanh thu theo tháng + loại xe
revenue = merged_2025.groupby(['thang', 'loaiXe'])['giaThucTe'].sum().reset_index()

# Biểu đồ xe máy
xe_may = revenue[revenue['loaiXe'] == 'XeMay']
fig_xemay = px.bar(xe_may, x='thang', y='giaThucTe', title="Doanh Thu Xe Máy 2025")
st.plotly_chart(fig_xemay)

# Biểu đồ ô tô
oto = revenue[revenue['loaiXe'] == 'Oto']
fig_oto = px.bar(oto, x='thang', y='giaThucTe', title="Doanh Thu Ô Tô 2025")
st.plotly_chart(fig_oto)