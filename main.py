"""Chương trình menu dòng lệnh theo dõi điện tiêu thụ EVN. Chạy: python main.py"""
from dien_nang import make_usage, check_int, build_prefix, usage_between, compare_previous, peak_period, periods_over


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN - ĐIỆN TIÊU THỤ THEO NGÀY =====")
    print("1. Xem chỉ số từng ngày")
    print("2. Tổng điện trong khoảng ngày")
    print("3. So với kỳ liền trước")
    print("4. Kỳ dùng nhiều điện nhất")
    print("5. Các kỳ vượt ngưỡng")
    print("6. Thoát")


def ask_range(days):
    """Có sẵn. Hỏi ngày đầu, ngày cuối; trả (first, last)."""
    first = check_int(input("Từ ngày: "), 1, days, "Ngày")
    return first, check_int(input("Đến ngày: "), 1, days, "Ngày")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>". Mảng cộng dồn dựng MỘT lần."""
    usage = make_usage()
    prefix = build_prefix(usage)
    days = len(usage)
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                for index in range(days):
                    print(f"Ngày {index + 1}: {usage[index]} kWh")
                print(f"Có {days} ngày, tổng {prefix[-1]} kWh")
            elif choice == "2":
                first, last = ask_range(days)
                total = usage_between(prefix, first, last)
                print(f"Ngày {first} đến {last}: {total} kWh")
            elif choice == "3":
                first, last = ask_range(days)
                current, previous, difference = compare_previous(prefix, first, last)
                if previous is None:
                    print(f"Ngày {first} đến {last}: {current} kWh, chưa đủ dữ liệu kỳ trước")
                else:
                    print(f"Ngày {first} đến {last}: {current} kWh, kỳ trước {previous} kWh, chênh {difference:+d} kWh")
            elif choice == "4":
                k = check_int(input("Số ngày: "), 1, days, "Số ngày")
                start, total = peak_period(prefix, k)
                print(f"Kỳ {k} ngày dùng nhiều nhất: ngày {start} đến {start + k - 1}, {total} kWh")
            elif choice == "5":
                k = check_int(input("Số ngày: "), 1, days, "Số ngày")
                limit = check_int(input("Ngưỡng (kWh): "), 0, 1000000, "Ngưỡng")
                starts = periods_over(prefix, k, limit)
                if starts:
                    print(f"Có {len(starts)} kỳ {k} ngày vượt {limit} kWh, bắt đầu từ ngày: " + ", ".join(str(start) for start in starts))
                else:
                    print(f"Không có kỳ {k} ngày nào vượt {limit} kWh")
            elif choice == "6":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:
            print("Lỗi: " + str(error))


if __name__ == "__main__":
    main()
