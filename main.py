"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    history = []
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            text = input("Số tiền đổi (đồng): ")
            try:
                amount = parse_amount(text)
                notes = fewest_notes(amount)
                detail = ", ".join(f"{count} tờ {money(denom)}" for denom, count in notes)
                print(f"Đổi: {detail}")
                history.append((amount, detail))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub_choice = input("Chọn giải pháp: ").strip()
            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            text = input("Số tiền đổi (đồng): ")
            try:
                amount = parse_amount(text)
                ways = count_ways_v1(amount) if sub_choice == "1" else count_ways_v2(amount)
                print(f"Có {ways} cách đổi {money(amount)}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            if not history:
                print("Chưa có lượt đổi nào.")
            else:
                for idx, (amount, detail) in enumerate(history, 1):
                    print(f"{idx}. Đã đổi: {money(amount)} ({detail})")
        elif choice == "4":
            print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for amount, ms_v1, ms_v2 in benchmark(AMOUNTS):
                print(f"{money(amount)} | {ms_v1:.2f} | {ms_v2:.3f}")
        elif choice == "5":
            print("Chúc mừng năm mới! Hẹn gặp lại.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()