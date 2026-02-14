import streamlit as st
import pandas as pd
import time
from utils.helpers import read_df, save_df, VEHICLES_PATH

st.title("Quản Lý Xe Đang Bán")

# Đọc dữ liệu
df = read_df(VEHICLES_PATH)

if df.empty:
    st.info("Hiện chưa có xe nào trong danh sách. Hãy thêm xe mới bên dưới.")
    columns = [
        "maXe", "loaiXe", "hang", "mauSac", "namSanXuat",
        "giaBan", "dungTichXyLanh", "soChoNgoi", "daBan"
    ]
    df = pd.DataFrame(columns=columns)

# Phân trang
page_size = 5
total_rows = len(df)
total_pages = max(1, (total_rows + page_size - 1) // page_size)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    current_page = st.number_input("Trang", min_value=1, max_value=total_pages, value=1, step=1, key="xe_page")

start = (current_page - 1) * page_size
end = start + page_size
page_df = df.iloc[start:end]

st.dataframe(page_df.style.format({"giaBan": "{:,.0f} ₫"}), use_container_width=True, hide_index=True)
st.caption(f"Hiển thị {len(page_df)} / {total_rows} xe")

# Chọn xe để sửa/xóa
st.subheader("Chọn xe để sửa hoặc xóa")

if not df.empty:
    # Thêm placeholder ở đầu danh sách
    xe_list = ["Nhập xe mới"] + df["maXe"].tolist()

    selected = st.selectbox(
        "Mã xe",
        options=xe_list,
        index=0,  # Mặc định chọn "Nhập xe mới"
        key="select_xe"
    )

    # Xử lý placeholder
    if selected == "Nhập xe mới":
        selected = ""  # Không chọn xe nào → chế độ thêm mới

    if selected:  # Chỉ khi chọn mã xe thật (không phải placeholder)
        xe_data = df[df["maXe"] == selected].iloc[0]

        if st.button(f"🗑️ Xóa xe {selected}", type="primary"):
            df = df[df["maXe"] != selected].copy()
            save_df(df, VEHICLES_PATH)
            st.success(f"Đã xóa xe {selected} thành công!")
            time.sleep(1.5)  # Giữ thông báo lâu hơn
            st.rerun()       # Load lại trang để reset form và bảng

# Form thêm/sửa
form_key = f"xe_form_v{selected or 'new'}"

with st.form(form_key, clear_on_submit=True):
    is_edit = selected != ""
    defaults = xe_data.to_dict() if is_edit else {}

    c1, c2 = st.columns(2)
    with c1:
        maXe = st.text_input("Mã xe *", value=defaults.get("maXe", ""), disabled=is_edit, key=f"maXe_{form_key}")
    with c2:
        loaiXe = st.selectbox("Loại xe *", ["XeMay", "Oto"], index=0 if not is_edit else ["XeMay", "Oto"].index(defaults.get("loaiXe", "XeMay")), key=f"loaiXe_{form_key}")

    c3, c4 = st.columns(2)
    with c3:
        hang = st.text_input("Hãng", value=defaults.get("hang", ""), key=f"hang_{form_key}")
    with c4:
        mauSac = st.text_input("Màu sắc", value=defaults.get("mauSac", ""), key=f"mauSac_{form_key}")

    c5, c6 = st.columns(2)
    with c5:
        namSanXuat = st.number_input("Năm sản xuất", 1900, 2030, int(defaults.get("namSanXuat", 2024)), key=f"nam_{form_key}")
    with c6:
        giaBan = st.number_input("Giá bán (₫)", 0, step=100000, value=int(defaults.get("giaBan", 0)), format="%d", key=f"gia_{form_key}")

    c7, c8 = st.columns(2)
    with c7:
        dungTichXyLanh = st.number_input("Dung tích xy-lanh (cc) - xe máy", 0, value=int(defaults.get("dungTichXyLanh", 0)) if pd.notna(defaults.get("dungTichXyLanh")) else 0, disabled=(loaiXe == "Oto"), key=f"xy_{form_key}")
    with c8:
        soChoNgoi = st.number_input("Số chỗ ngồi - ô tô", 0, value=int(defaults.get("soChoNgoi", 0)) if pd.notna(defaults.get("soChoNgoi")) else 0, disabled=(loaiXe == "XeMay"), key=f"cho_{form_key}")

    daBan = st.checkbox("Đã bán", value=bool(defaults.get("daBan", 0)), key=f"daBan_{form_key}")

    submitted = st.form_submit_button("Lưu xe", type="primary", use_container_width=True)

    if submitted:
        st.write("Submit được trigger!")  # test dòng này

        if not maXe.strip():
            st.error("Mã xe không được để trống!")
        elif loaiXe == "XeMay" and dungTichXyLanh <= 0:
            st.error("Xe máy cần dung tích xy-lanh > 0")
        elif loaiXe == "Oto" and soChoNgoi <= 0:
            st.error("Ô tô cần số chỗ ngồi > 0")
        else:
            new_row = {
                "maXe": maXe.strip(),
                "loaiXe": loaiXe,
                "hang": hang.strip(),
                "mauSac": mauSac.strip(),
                "namSanXuat": namSanXuat,
                "giaBan": giaBan,
                "dungTichXyLanh": dungTichXyLanh if loaiXe == "XeMay" else None,
                "soChoNgoi": soChoNgoi if loaiXe == "Oto" else None,
                "daBan": 1 if daBan else 0
            }

            if is_edit:
                idx = df[df["maXe"] == maXe].index[0]
                df.loc[idx] = new_row
                st.success(f"Đã cập nhật xe {maXe} thành công!")
            else:
                if maXe.strip() in df["maXe"].values:
                    st.error(f"Mã xe {maXe} đã tồn tại!")
                else:
                    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                    st.success(f"Thêm xe {maXe} thành công!")

            save_df(df, VEHICLES_PATH)
            time.sleep(1.5)
            st.rerun()  # load lại trang ở đây