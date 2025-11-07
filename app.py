import os
from datetime import datetime
from io import BytesIO

import pandas as pd
import streamlit as st


EXCEL_FILE_PATH = os.path.join(os.path.dirname(__file__), "data.xlsx")
EXCEL_SHEET_NAME = "Data"


def ensure_excel_initialized() -> None:
	"""Create the Excel file with headers if it does not exist."""
	if os.path.exists(EXCEL_FILE_PATH):
		return
	columns = [
		"Name",
		"Email",
		"Age",
		"Notes",
		"Timestamp",
	]
	df = pd.DataFrame(columns=columns)
	with pd.ExcelWriter(EXCEL_FILE_PATH, engine="openpyxl") as writer:
		df.to_excel(writer, index=False, sheet_name=EXCEL_SHEET_NAME)


def load_dataframe() -> pd.DataFrame:
	"""Load the current Excel data as a DataFrame (empty if not initialized)."""
	ensure_excel_initialized()
	return pd.read_excel(EXCEL_FILE_PATH, sheet_name=EXCEL_SHEET_NAME)


def append_row_to_excel(row: dict) -> None:
	"""Append a single row (dict) to the Excel file."""
	df = load_dataframe()
	new_df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
	with pd.ExcelWriter(EXCEL_FILE_PATH, engine="openpyxl") as writer:
		new_df.to_excel(writer, index=False, sheet_name=EXCEL_SHEET_NAME)


def get_excel_download_bytes(df: pd.DataFrame) -> bytes:
	"""Return an .xlsx binary stream of the provided DataFrame for download."""
	buffer = BytesIO()
	with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
		df.to_excel(writer, index=False, sheet_name=EXCEL_SHEET_NAME)
	buffer.seek(0)
	return buffer.read()


def main() -> None:
	st.set_page_config(page_title="Data Entry to Excel", page_icon="🧾", layout="centered")
	st.title("🧾 Ứng dụng nhập liệu cập nhật Excel")
	st.caption("Nhập dữ liệu trên web, hệ thống sẽ lưu vào file Excel.")

	ensure_excel_initialized()

	with st.expander("Cấu hình", expanded=False):
		st.write("Đường dẫn file Excel:")
		st.code(EXCEL_FILE_PATH)

	st.subheader("Nhập dữ liệu mới")
	with st.form("data_entry_form", clear_on_submit=True):
		name = st.text_input("Họ và tên", placeholder="Nguyễn Văn A")
		email = st.text_input("Email", placeholder="example@email.com")
		age = st.number_input("Tuổi", min_value=0, max_value=120, value=25, step=1)
		notes = st.text_area("Ghi chú", placeholder="Ghi chú thêm (không bắt buộc)")
		submitted = st.form_submit_button("Lưu vào Excel")

		if submitted:
			if not name:
				st.error("Vui lòng nhập Họ và tên.")
				st.stop()
			if email and "@" not in email:
				st.error("Email không hợp lệ.")
				st.stop()

			row = {
				"Name": name.strip(),
				"Email": email.strip(),
				"Age": int(age),
				"Notes": notes.strip(),
				"Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
			}
			append_row_to_excel(row)
			st.success("Đã lưu dữ liệu vào Excel thành công!")

	st.divider()
	st.subheader("Dữ liệu hiện có")
	df = load_dataframe()
	st.dataframe(df, use_container_width=True)

	col1, col2 = st.columns(2)
	with col1:
		if st.button("Làm mới dữ liệu"):
			st.rerun()
	with col2:
		dl_bytes = get_excel_download_bytes(df)
		st.download_button(
			label="Tải về file Excel",
			data=dl_bytes,
			file_name="data.xlsx",
			mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
		)


if __name__ == "__main__":
	main()


