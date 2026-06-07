student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


# Hàm phụ trợ tính điểm trung bình
def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


# Hàm phụ trợ xếp loại
def get_rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


# Hàm phụ trợ tìm sinh viên theo mã
def find_student_by_id(student_id):
    for i in range(len(student_records)):
        if student_records[i]["student_id"] == student_id:
            return i
    return -1


# Chức năng 1
def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- BẢNG ĐIỂM SINH VIÊN ---")

    for i in range(len(records)):
        avg = calculate_average(records[i])
        rank = get_rank(avg)

        print(
            f'{i+1}. [{records[i]["student_id"]}] '
            f'{records[i]["name"]} | '
            f'Toán: {records[i]["math"]} | '
            f'Lý: {records[i]["physics"]} | '
            f'Hóa: {records[i]["chemistry"]} | '
            f'ĐTB: {avg:.2f} - {rank}'
        )

    print("---------------------------")


# Chức năng 2
def update_student_score(records):
    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    index = find_student_by_id(student_id)

    if index == -1:
        print(
            f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!"
        )
        return

    print("1. Toán")
    print("2. Lý")
    print("3. Hóa")

    subject = input(
        "Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "
    )

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))

            if new_score < 0 or new_score > 10:
                print(
                    "Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!"
                )
                continue

            break

        except ValueError:
            print(
                "Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!"
            )

    if subject == "1":
        records[index]["math"] = new_score
        print(
            f">> Đã cập nhật điểm Toán của sinh viên '{records[index]['name']}' thành {new_score}."
        )

    elif subject == "2":
        records[index]["physics"] = new_score
        print(
            f">> Đã cập nhật điểm Lý của sinh viên '{records[index]['name']}' thành {new_score}."
        )

    elif subject == "3":
        records[index]["chemistry"] = new_score
        print(
            f">> Đã cập nhật điểm Hóa của sinh viên '{records[index]['name']}' thành {new_score}."
        )

    else:
        print("Môn học không hợp lệ!")


# Chức năng 3
def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    passed = 0
    failed = 0

    for i in range(len(records)):
        avg = calculate_average(records[i])

        if avg >= 5:
            passed += 1
        else:
            failed += 1

    total = len(records)

    passed_percent = passed / total * 100
    failed_percent = failed / total * 100

    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên ({passed_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên ({failed_percent:.2f}%)"
    )
    print("----------------------")


# Chức năng 4
def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    max_avg = calculate_average(records[0])

    for i in range(1, len(records)):
        avg = calculate_average(records[i])

        if avg > max_avg:
            max_avg = avg
            top_student = records[i]

    print("--- VINH DANH THỦ KHOA ---")
    print(
        f" Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})"
    )
    print(f" Điểm Trung Bình: {max_avg:.2f}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!"
    )
    print("--------------------------")


# Main
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")