def clock_in(attendance_book):

    emp_id = input("Nhập mã nhân viên: ")
    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")

    # kiểm tra trùng id
    for employee in attendance_book:
        if employee["id"] == emp_id:
            print("Mã nhân viên đã tồn tại!")
            return

    new_employee = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }

    attendance_book.append(new_employee)

    print(
        f"Thành công: Đã ghi nhận {emp_id} "
        f"chấm công vào lúc {time_in}!"
    )


def clock_out(attendance_book):

    emp_id = input("Nhập mã nhân viên: ")

    time_out = input(
        "Nhập giờ ra (HH:MM): "
    )

    for employee in attendance_book:

        if employee["id"] == emp_id:

            old_clock_in = employee["times"][0]

            # tạo tuple mới
            new_times = (
                old_clock_in,
                time_out
            )

            # ghi đè tuple
            employee["times"] = new_times

            print(
                f"{emp_id} đã chấm công ra lúc {time_out}"
            )

            return

    print("Không tìm thấy nhân viên!")
