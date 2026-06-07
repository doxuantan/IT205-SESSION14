grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


# Hàm phụ trợ tìm học sinh theo ID
def find_student(book, student_id):
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            return i
    return -1


# Chức năng 1
def display_grades(book):
    if len(book) == 0:
        print("Danh sách học sinh đang trống!")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-" * 70)

    for i in range(len(book)):
        math_score = book[i]["info"][0]
        english_score = book[i]["info"][1]
        avg = (math_score + english_score) / 2

        print(
            f'{book[i]["id"]:<6} | '
            f'{book[i]["name"]:<20} | '
            f'{math_score:<9} | '
            f'{english_score:<8} | '
            f'{avg:.2f}'
        )

    print("-" * 70)


# Chức năng 2
def add_student(book):
    while True:
        student_id = input(
            "Nhập mã học sinh mới: "
        ).strip().upper()

        if find_student(book, student_id) != -1:
            print(
                f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác."
            )
        else:
            break

    student_name = input(
        "Nhập tên học sinh: "
    ).title()

    math_score = float(
        input("Nhập điểm Toán: ")
    )

    english_score = float(
        input("Nhập điểm Anh: ")
    )

    new_student = {
        "id": student_id,
        "name": student_name,
        "info": (math_score, english_score)
    }

    book.append(new_student)

    print(
        f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!"
    )


# Chức năng 3
def update_scores(book):
    student_id = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    new_math = float(
        input("Nhập điểm Toán mới: ")
    )

    new_english = float(
        input("Nhập điểm Anh mới: ")
    )

    # Ghi đè tuple mới
    book[index]["info"] = (
        new_math,
        new_english
    )

    print(
        f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!"
    )


# Chức năng 4
def delete_student(book):
    student_id = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    index = find_student(book, student_id)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    book.pop(index)

    print(
        f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!"
    )


# Main
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:
            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()