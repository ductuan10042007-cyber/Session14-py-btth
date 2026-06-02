grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    if len(book) == 0:
        print("Danh sách trống!")
        return

    print(f"{'MÃ SV':<10}{'TÊN HỌC SINH':<20}{'TOÁN':<10}{'ANH':<10}{'ĐTB':<10}")

    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        avg = (math_score + english_score) / 2

        print(
            f"{student['id']:<10}"
            f"{student['name']:<20}"
            f"{math_score:<10}"
            f"{english_score:<10}"
            f"{avg:<10.2f}"
        )


def add_student(book):
    print("\n--- THÊM HỌC SINH ---")

    student_id = input("Nhập mã học sinh: ")

    for student in book:
        if student["id"] == student_id:
            print("Mã học sinh đã tồn tại!")
            return

    name = input("Nhập tên học sinh: ")

    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))

    info = (math_score, english_score)

    new_student = {
        "id": student_id,
        "name": name,
        "info": info
    }

    book.append(new_student)

    print("Đã thêm học sinh thành công!")


def update_scores(book):
    print("\n--- CẬP NHẬT ĐIỂM ---")

    student_id = input("Nhập mã học sinh cần cập nhật: ")

    for student in book:

        if student["id"] == student_id:

            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))

            student["info"] = (new_math, new_english)

            print("Đã cập nhật điểm thành công!")
            return

    print("Không tìm thấy học sinh!")


def delete_student(book):
    print("\n--- XÓA HỌC SINH ---")

    student_id = input("Nhập mã học sinh cần xóa: ")

    for student in book:

        if student["id"] == student_id:
            book.remove(student)

            print("Đã xóa học sinh thành công!")
            return

    print("Không tìm thấy học sinh!")


def main():

    while True:

        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ =====")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_grades(grade_book)

        elif choice == "2":
            add_student(grade_book)

        elif choice == "3":
            update_scores(grade_book)

        elif choice == "4":
            delete_student(grade_book)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()