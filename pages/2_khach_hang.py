import streamlit as st
from utils.helpers import read_df, save_df, CUSTOMERS_PATH, SALES_PATH, calculate_age

st.title("Quản Lý Khách Hàng")

df = read_df(CUSTOMERS_PATH)
st.dataframe(df)

# Form thêm khách (check tuổi)
with st.form("form_khach"):
    maKH = st.text_input("Mã KH")
    hoTen = st.text_input("Họ tên")
    sdt = st.text_input("SĐT")
    ngaySinh = st.date_input("Ngày sinh")
    submitted = st.form_submit_button("Thêm")
    if submitted:
        age = calculate_age(str(ngaySinh))
        if age < 18:
            st.error("Khách phải ≥ 18 tuổi!")
        else:
            # append vào df → save
            pass

# Xóa khách: chọn maKH → xóa dòng khách + xóa giao dịch liên quan trong sales.csv