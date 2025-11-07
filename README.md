# Streamlit Excel Data Entry App

## Yêu cầu
- Python 3.9+
- Windows PowerShell hoặc Command Prompt

## Cài đặt
```bash
pip install -r requirements.txt
```

## Chạy ứng dụng
```bash
streamlit run app.py
```

Ứng dụng sẽ mở trên trình duyệt (mặc định `http://localhost:8501`). Dữ liệu sẽ được lưu vào file `data.xlsx` cùng thư mục.

## Tùy biến
- Mặc định có các cột: `Name, Email, Age, Notes, Timestamp`.
- Bạn có thể chỉnh sửa danh sách trường trong file `app.py` (hàm `ensure_excel_initialized` và form nhập liệu) theo nhu cầu.

