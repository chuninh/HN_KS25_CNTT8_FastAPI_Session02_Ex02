"""
1.Endpoint hiện tại trong source code là:GET /student
2.gọi GET /students lại bị lỗi 404 Not Found vì :
    trong chương trình chỉ khai báo route:@app.get("/student") mà không có route
3.Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên:
    Theo quy ước RESTful:
        Danh sách tài nguyên dùng danh từ số nhiều
        Một tài nguyên dùng đường dẫn có ID
4.dòng return students[0] chưa đúng với yêu cầu nghiệp vụ vì:
    chỉ trả về phần tử đầu tiên của danh sách trong khi yêu cầu của khách hàng là:Trả về toàn bộ danh sách sinh viên
5.API đúng theo yêu cầu khách hàng nên có đường dẫn là :
    GET /students
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {
        "id": 1,
        "name": "An",
    },
    {
        "id": 2,
        "name": "Bình",
    },
    {
        "id": 3,
        "name": "Cường",
    }
]

@app.get("/students")
def get_students():
    return students