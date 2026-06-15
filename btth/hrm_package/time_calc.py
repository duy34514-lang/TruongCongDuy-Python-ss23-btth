from datetime import datetime


def evaluate_flex_time(attendance_book):

    print("\n--- ĐÁNH GIÁ FLEX TIME ---")

    for employee in attendance_book:

        emp_id = employee["id"]

        clock_in, clock_out = employee["times"]

        if clock_in is None or clock_out is None:
            continue

        start = datetime.strptime(
            clock_in,
            "%H:%M"
        )

        end = datetime.strptime(
            clock_out,
            "%H:%M"
        )

        limit = datetime.strptime(
            "10:00",
            "%H:%M"
        )

        work_time = end - start

        if start > limit:

            print(
                f"{emp_id} - Vi phạm: "
                "Đến muộn quá 90 phút."
            )

        elif work_time.seconds < 9 * 60 * 60:

            print(
                f"{emp_id} - Vi phạm: "
                "Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ."
            )

        else:

            print(
                f"{emp_id} - Hợp lệ: "
                "Hoàn thành ca làm việc."
            )
