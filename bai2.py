
# Phần 1: Phân tích lỗi

# . Endpoint hiện tại trong source code là gì?

# @app.get("/student")

# . Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# o Hệ thống chưa khai báo đường dẫn

# · Vì sao tên endpoint /student chưa phù hợp?

# /student là số ít, không đại diện cho một danh sách.

# · Vì sao dòng return students[0] chưa đúng nghiệp vụ?

# Chỉ trả về sinh viên đầu tiên thay vì cả danh sách.

# · API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# GET /students

# sửa code 
from fastapi import FastAPI

app = FastAPI()

# Giả sử đây là danh sách dữ liệu sinh viên hiện có trong hệ thống
students = [
    {"id": 1, "name": "Nguyen Van A", "age": 20},
    {"id": 2, "name": "Tran Thi B", "age": 21},
    {"id": 3, "name": "Le Van C", "age": 22}
]
# SỬA LỖI: Cấu hình đúng đường dẫn số nhiều "/students" theo yêu cầu khách hàng
@app.get("/students")
def get_all_students():  # Đổi tên hàm rõ nghĩa: lấy tất cả sinh viên
    
    # SỬA LỖI: Trả về toàn bộ mảng danh sách, không dùng [0]
    return students 
