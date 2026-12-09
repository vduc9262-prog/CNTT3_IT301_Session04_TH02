"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                money_text = input("Tiền gửi (đồng): ")
                rate_text = input("Lãi suất (%/năm): ")
                principal = parse_money(money_text)
                rate_bp = parse_rate(rate_text)
                rate_display = f"{rate_bp // 100}.{rate_bp % 100:02d}"
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_display}%/năm.")

            elif choice == "2":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                result = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(result)}")

            elif choice == "3":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                target_text = input("Số tiền mục tiêu (đồng): ")
                target = parse_money(target_text)
                months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {months} tháng để đạt {money(target)}.")

            elif choice == "4":
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue
                years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
                table = yearly_table(principal, rate_bp, years)
                for i, bal in enumerate(table, 1):
                    print(f"Năm {i}: {money(bal)}")

            elif choice == "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
