Python


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tạo dữ liệu
data = {
    "Họ và tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Anh Dũng", "Hoàng Thu Hà",
        "Vũ Ngọc Lan", "Đặng Quang Minh", "Bùi Hải Nam", "Đỗ Gia Phúc", "Ngô Huyền Trang"
    ],
    "Chuyên cần": [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 10.0],
    "Giữa kỳ":    [7.5, 8.0, 6.5, 9.0, 7.0, 4.5, 8.5, 6.5, 7.5, 9.0],
    "Cuối kỳ":    [8.0, 8.0, 6.0, 9.0, 7.0, 4.0, 8.5, 6.8, 7.4, 9.4]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# 4. Thống kê
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = int((df["Tổng kết"] >= 5.0).sum())

# --- GIAO DIỆN WEB APP ---
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, hide_index=True)

st.subheader("2. Thống kê lớp học")
col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")

col3, col4 = st.columns(2)
col3.metric("Điểm cao nhất", f"{sv_cao_nhat['Tổng kết']:.2f}", sv_cao_nhat["Họ và tên"])
col4.metric("Điểm thấp nhất", f"{sv_thap_nhat['Tổng kết']:.2f}", sv_thap_nhat["Họ và tên"], delta_color="inverse")

st.subheader("3. Tra cứu điểm theo sinh viên")
chon_sv = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
thong_tin = df[df["Họ và tên"] == chon_sv].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", f"{thong_tin['Chuyên cần']:.1f}")
c2.metric("Giữa kỳ", f"{thong_tin['Giữa kỳ']:.1f}")
c3.metric("Cuối kỳ", f"{thong_tin['Cuối kỳ']:.1f}")
c4.metric("Tổng kết", f"{thong_tin['Tổng kết']:.2f}")
c5.metric("Xếp loại", thong_tin["Xếp loại"])

st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.barh(df["Họ và tên"], df["Tổng kết"], color="#4A90E2")
ax.invert_yaxis()
ax.set_xlim(0, 10.5)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=12, fontweight="bold")
ax.grid(axis="x", linestyle="--", alpha=0.5)

for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.15, bar.get_y() + bar.get_height() / 2, f"{w:.2f}", va="center")

plt.tight_layout()
st.pyplot(fig)

st.divider()
st.caption("Thực hiện bởi: Nguyễn Thị Linh Phương | MSSV: 045308005153")
