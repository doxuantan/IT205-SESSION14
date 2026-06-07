# # cú pháp khai báo hàm
# def say_hello():
#     print("HELLO XUÂN TÂN")
# say_hello()

# def sumdemo(a = 10, b = 15):
#     print(f"{a} + {b} = {a + b}")

# sumdemo(10)

# # tham số từ khóa
# def show_fullname(frist_name, last_name):
#     print(f"{frist_name} {last_name}")

# show_fullname(last_name = "Tân", frist_name = "Đỗ Xuân")


# # tính tổng các số truyền vào hàm

# def total(*number):
#     print(f"Tổng các số là: {sum(number)}")

# total(1, 2, 3)


# tạo menu gồm 3 chức năng menu phải dùng func
student = []
def menu_choice():
    while True:
        print("---- MENU ----")
        print("1. Cho người dùng nhập vào số lượng sv và nhập từng sinh viên vào mảng")
        print("2. Hiển thị danh sách sinh viên")
        print("3. Tìm kiếm sinh viên theo tên do người dùng nhập vào")

def input_student():
    stock = int(input("Nhập vào số lượng sinh viên: "))
    for i in range(1, stock + 1):
        print(f"Sinh viên thứ {i + 1}")
        stu_id = input("Nhập vào mã sinh viên: ")
        stu_name = input("Nhập vào tên sinh viên")
        new_std = {"id": stu_id, "name": stu_name}
        student.append(new_std)


