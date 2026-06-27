"""
Endpoint hiện tại là /student nên khi gọi /students sẽ báo 404 Not Found.
Tên endpoint /student chưa đúng yêu cầu vì chỉ thể hiện một sinh viên, trong khi cần lấy danh sách.
Dòng return students[0] chỉ trả về sinh viên đầu tiên, không phải toàn bộ danh sách.
Cần đổi endpoint thành /students và trả về students để đáp ứng đúng yêu cầu nghiệp vụ.
"""

from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_students():
    return students