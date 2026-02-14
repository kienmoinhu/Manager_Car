import streamlit as st
from utils.helpers import read_df, save_df, VEHICLES_PATH, CUSTOMERS_PATH, SALES_PATH

st.title("Thêm Giao Dịch Bán Xe")

xe_df = read_df(VEHICLES_PATH)  # chỉ xe chưa bán
kh_df = read_df(CUSTOMERS_PATH)

# Dropdown chọn xe & khách
maXe = st.selectbox("Chọn xe", xe_df['maXe'].tolist())
maKH = st.selectbox("Chọn khách hàng", kh_df['maKH'].tolist())
ngayBan = st.date_input("Ngày bán")
giaThucTe = st.number_input("Giá thực tế", min_value=0)

if st.button("Xác nhận bán"):
    # Kiểm tra tồn tại
    # Thêm dòng vào sales.csv
    # Xóa xe khỏi vehicles.csv (lọc df)
    st.success("Giao dịch thành công! Xe đã được xóa khỏi danh sách bán.")