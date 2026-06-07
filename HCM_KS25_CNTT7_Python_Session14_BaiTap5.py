student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


# Hàm phụ trợ tìm học viên
def find_student(records, student_id):
    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            return i
    return -1


# Chức năng 1
def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for i in range(len(records)):
        if records[i]["current_points"] < 500:
            status = "Cần tích lũy thêm"
        elif records[i]["current_points"] <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"

        print(
            f'{i + 1}. Mã: {records[i]["student_id"]} | '
            f'Tên: {records[i]["name"]} | '
            f'Hiện có: {records[i]["current_points"]} | '
            f'Đã tiêu: {records[i]["spent_points"]} | '
            f'Hoàn trả: {records[i]["refunded_points"]} | '
            f'Hệ số: x{records[i]["multiplier"]} | '
            f'Trạng thái: {status}'
        )

    print("----------------------")


# Chức năng 2
def redeem_rewards(records):
    student_id = input(
        "Nhập mã học viên đổi quà: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    points = input("Nhập số điểm cần tiêu: ")

    if points.isdigit() == False:
        print("Vui lòng nhập số nguyên dương!")
        return

    points = int(points)

    if points <= 0:
        print("Vui lòng nhập số nguyên dương!")
        return

    if points > records[index]["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return

    records[index]["current_points"] -= points
    records[index]["spent_points"] += points

    print(
        f">> Giao dịch thành công! "
        f"'{records[index]['name']}' đã tiêu {points} điểm. "
        f"Số dư còn lại: {records[index]['current_points']} điểm."
    )


# Chức năng 3
def appeal_score(records):
    student_id = input(
        "Nhập mã học viên cần phúc khảo: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    points = input("Nhập số điểm hoàn lại: ")

    if points.isdigit() == False:
        print("Vui lòng nhập số nguyên dương!")
        return

    points = int(points)

    if points <= 0:
        print("Vui lòng nhập số nguyên dương!")
        return

    if points > records[index]["spent_points"]:
        print(
            "Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!"
        )
        return

    records[index]["spent_points"] -= points
    records[index]["current_points"] += points
    records[index]["refunded_points"] += points

    print(
        f">> Hoàn điểm thành công! "
        f"'{records[index]['name']}' được cộng lại {points} điểm."
    )


# Chức năng 4
def activate_multiplier(records):
    student_id = input(
        "Nhập mã học viên nhận hệ số: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    multiplier = input(
        "Nhập hệ số nhân mới (1.0 - 3.0): "
    )

    if multiplier.replace(".", "", 1).isdigit() == False:
        print(
            "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
        )
        return

    multiplier = float(multiplier)

    if multiplier < 1.0 or multiplier > 3.0:
        print(
            "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
        )
        return

    records[index]["multiplier"] = multiplier

    print(
        f">> Đã kích hoạt hệ số x{multiplier} "
        f"cho học viên '{records[index]['name']}'."
    )


# Chức năng 5
def grade_assignment(records):
    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    points = input(
        "Nhập số điểm gốc đạt được: "
    )

    if points.isdigit() == False:
        print("Vui lòng nhập số nguyên dương!")
        return

    points = int(points)

    if points <= 0:
        print("Vui lòng nhập số nguyên dương!")
        return

    actual_points = points * records[index]["multiplier"]

    records[index]["current_points"] += actual_points

    print(
        f">> Hệ số hiện tại của "
        f"'{records[index]['name']}' là "
        f"x{records[index]['multiplier']}."
    )

    print(
        f">> Điểm thực nhận: {actual_points}"
    )

    print(
        f">> Đã cộng {actual_points} điểm vào tài khoản!"
    )


while True:
    print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
    print("1. Hiển thị sao kê điểm số")
    print("2. Đổi điểm lấy phần thưởng")
    print("3. Phúc khảo bài thi (Hoàn điểm)")
    print("4. Kích hoạt (Hệ số nhân điểm)")
    print("5. Chấm bài (thêm điểm)")
    print("6. Thoát chương trình")
    print("=====================================================")

    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case "1":
            display_statements(student_records)

        case "2":
            redeem_rewards(student_records)

        case "3":
            appeal_score(student_records)

        case "4":
            activate_multiplier(student_records)

        case "5":
            grade_assignment(student_records)

        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")