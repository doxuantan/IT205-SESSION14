students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


 # Hiển thị danh sách học viên 
def display_students(students):
    if len(students) == 0:
        print("Lỗi: Danh sách học viên hiện đang rỗng vui lòng thêm sinh viên vào!")
    else:
        print("--- BẢNG THỐNG KÊ QUẢN LÝ SINH VIÊN ---")
        for i in range(len(students)):
            print(f'{i + 1} Mã: {students[i]["student_id"]:<4}  | Tên: {students[i]["name"]:<24}  | Toán: {students[i]["math_score"]:<4}  | Anh: {students[i]["english_score"]}')



def add_student():
    p_id_students = input("Nhập vào mã học viên: ").strip().upper()
    p_name_students = input("Nhập vào tên học viên: ").title()

    p_math_score = float(input("Nhập vào điểm toán: "))
    p_english_score = float(input("Nhập vào điểm anh: "))

    if validate_score(p_math_score, p_english_score):
        students.append({
            "student_id": p_id_students,
            "name": p_name_students,
            "math_score": p_math_score,
            "english_score": p_english_score
        })
        print("==> Thêm học viên thành công")


# hàm phụ trợ (Helper function)
def validate_score(p_math_score, p_english_score):
    if p_math_score < 0 or p_math_score > 10:
        print("Điểm toán phải nằm trong khoảng từ 0 - 10")
        return False

    if p_english_score < 0 or p_english_score > 10:
        print("Điểm anh phải nằm trong khoảng từ 0 - 10")
        return False

    return True
    
# Chức năng 3: Cập nhật điểm thi theo mã học viên
def update_score():
    p_id_products_update = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(p_id_products_update)
    if index != -1:
        new_math_score = float(input("Nhập vào điểm toán mới: "))
        new_english_score = float(input("Nhập vào điểm tiếng anh mới: "))
        students[index]["math_score"] = new_math_score
        students[index]["english_score"] = new_english_score
    else:
            print(f"Không tìm thấy học viên mang mã [{p_id_products_update}]!")
# hàm phụ trợ cho hàm update
def find_student_by_id(p_id_products_update):
    for i in range(len(students)):
        if p_id_products_update == students[i]["student_id"]:
            return i
       
    return -1

# Chức năng 4: Đánh giá học lực
def evaluate_students():
    for i in range(len(students)):
        avg = (students[i]["math_score"] + students[i]["english_score"]) / 2

# Viết hàm get_rank(average_score) nhận vào điểm trung bình 
# và trả về chuỗi xếp loại
# def get_rank()

while True:
    print("=== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY ===")
    print("1. Hiển thị danh sách học viên ")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("=" * 60)
    choice = input("Nhập vào lựa chọn của bạn: ")
    match choice:
        case "1":
           display_students(students)
        case "2":
            add_student()
        case "3":
            update_score()
        case "4":
            evaluate_students()
            