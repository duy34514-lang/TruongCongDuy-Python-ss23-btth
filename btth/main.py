from hrm_package import (
    display_records,
    clock_in,
    clock_out,
    evaluate_flex_time
)


attendance_book = [

    {
        "id": "NV01",
        "name": "Nguyễn Văn A",
        "times": ("08:30", "17:30")
    },

    {
        "id": "NV02",
        "name": "Trần Thị B",
        "times": ("09:30", None)
    },

    {
        "id": "NV03",
        "name": "Lê Văn C",
        "times": ("10:15", "19:15")
    }

]


def menu():

    while True:

        print("""
=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===

1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình

==============================================
""")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":

            display_records(
                attendance_book
            )

        elif choice == "2":

            clock_in(
                attendance_book
            )

        elif choice == "3":

            clock_out(
                attendance_book
            )

        elif choice == "4":

            evaluate_flex_time(
                attendance_book
            )

        elif choice == "5":

            print("Đã thoát!")
            break

        else:

            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":

    menu()
