from fastapi import FastAPI

bai1 = FastAPI()

students = ["An", "Binh", "Cuong"]

@bai1.get("/students")
def get_students():
    return students

# FastAPI sẽ gọi hàm get_students() rồi trả kết quả cho Client và hàm là string nên
# Response nhận cũng là chuỗi

# API nên trả dữ liệu dưới dạng JSON vì nếu trả về string, Frontend không thể đọc dữ liệu như 1 danh sách

# Endpoint /getStudents chưa đúng RESTful vì sdung động từ get, nên đổi thành /studentsv