"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)
history = []


def best_choice():
    global history
    try:
        text = input("Số tiền đổi (đồng): ")
        amount = parse_amount(text)
        history.append(amount)
        lst = fewest_notes(amount)
        parts = [f"{i[1]} tờ {money(i[0])}" for i in lst]
        print("Đổi: " + ", ".join(parts))
    except ValueError as e:
        print(f"Lỗi: {e}")


def exchange_counts():
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    try:
        text = input("Số tiền đổi (đồng): ")
        amount = parse_amount(text)
        if choice == "1":
            ways = count_ways_v1(amount)
        else:
            ways = count_ways_v2(amount)
        print(f"Có {ways} cách đổi {money(amount)}.")
    except ValueError as e:
        print(f"Lỗi: {e}")


def print_history(i=0):
    if len(history) == 0:
        print("Chưa có lượt đổi nào.")
        return
    if i >= len(history):
        return
    print(f"Đã đổi: {money(history[i])}")
    print_history(i + 1)


def benchmark_test():
    print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
    lst = benchmark(AMOUNTS, 3)
    for i in range(len(lst)):
        print(f"{money(AMOUNTS[i])} | {lst[i][1]} | {lst[i][2]}")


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
    while True:
        show_menu()
        try:
            decision = int(input("Chọn chức năng (1-5): "))
            match decision:
                case 1:
                    best_choice()
                case 2:
                    exchange_counts()
                case 3:
                    print_history()
                case 4:
                    benchmark_test()
                case 5:
                    print("Chúc mừng năm mới! Hẹn gặp lại.")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()