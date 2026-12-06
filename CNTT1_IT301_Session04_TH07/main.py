"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)
history = []

def best_choice():
    global history
    try:
        amount = int(input("Nhap so tien: "))
        if amount < 10000 or amount > 3000000:
            raise ValueError
        else:
            history.append(amount)
            lst = fewest_notes(amount)
            for i in lst:
                print(f"Menh gia: {money(i[0])} So luong {i[1]}")
    except ValueError:
        print("Lỗi: So tien can phai la so nguyen duong va can it nhat 10000 va it hon 3000000")

def exchange_counts():
    global history
    try:
        amount = int(input("Nhap so tien"))
        if amount < 10000:
            raise ValueError
        else:
            history.append(amount)
            print(count_ways_v2(amount))
    except ValueError:
        print("Lỗi: So tien can phai la so nguyen duong va can it nhat 10000")

def print_history(i=0):
    if i>= len(history):
        return 0
    else:
        print(history[i])
    return print_history(i+1)

def benchmark_test():
    print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)") 
    lst = benchmark(AMOUNTS,3)
    for i in range(len(lst)):
        print(f"{money(AMOUNTS[i])}đ | {lst[i][1]} | {lst[i][2]}")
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
            decision = int(input("Nhap lua chon: "))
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
                    print("Thanks for using")
                    break
                case _:
                    print("Lỗi: Chi chon so nguyen tu 1 den 5")
        except ValueError:
            print("Lỗi: Chi chon so nguyen tu 1 den 5")


if __name__ == "__main__":
    main()
