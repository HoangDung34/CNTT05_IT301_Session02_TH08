"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if not vouchers:
        print("Lô voucher đang trống.")
        return
        
    sub_choice = input("1. Toàn bộ  2. k voucher gần nhất\nChọn cách xem: ").strip()
    if sub_choice == "1":
        for idx, item in enumerate(vouchers, start=1):
            print(f"{idx}. {item[0]} | {item[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif sub_choice == "2":
        k_str = input("Nhập k: ").strip()
        try:
            k = int(k_str)
            if k <= 0:
                print("Lỗi: Số voucher phải là số nguyên dương")
                return
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
            
        recent = vouchers[-k:][::-1]
        for item in recent:
            print(f"{item[0]} | {item[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    sub_choice = input("1. Giải pháp 1  2. Giải pháp 2\nChọn giải pháp: ").strip()
    if sub_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
        
    if sub_choice == "1":
        dups = find_duplicates_v1(vouchers)
    else:
        dups = find_duplicates_v2(vouchers)
        
    if not dups:
        print("Không có mã trùng.")
    else:
        dup_strs = [f"{code} ({count} lần)" for code, count in dups]
        print("Mã trùng: " + ", ".join(dup_strs))


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    res = benchmark(SIZES)
    
    t1_base = None
    t2_base = None
    
    for idx, (n, t1, t2) in enumerate(res):
        if idx == 0:
            t1_base = t1
            t2_base = t2
            print(f"{n} | {t1:.1f} | {t2:.1f}")
        else:
            ratio1 = t1 / t1_base if t1_base > 0 else 1.0
            ratio2 = t2 / t2_base if t2_base > 0 else 1.0
            print(f"{n} | {t1:.1f} (x{ratio1:.1f}) | {t2:.1f} (x{ratio2:.1f})")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ").strip()
            value_text = input("Giá trị (nghìn đồng): ").strip()
            try:
                new_item = issue(vouchers, code_text, value_text)
                print(f"Đã phát {new_item[0]} trị giá {new_item[1]}k. Lô có {len(vouchers)} voucher.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()