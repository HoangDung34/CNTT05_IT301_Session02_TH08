"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    code = str(code_text).strip().upper()
    if len(code) != 8 or not code.startswith("LZ") or not code.isalnum():
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")

    try:
        val = int(value_text)
    except ValueError:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    if val not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")

    new_item = [code, val]
    vouchers.append(new_item)
    return new_item


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    return sum(item[1] for item in vouchers)


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    result = []
    codes = [item[0] for item in vouchers]
    n = len(codes)
    
    for i in range(n):
        curr = codes[i]
  
        seen = False
        for j in range(i):
            if codes[j] == curr:
                seen = True
                break
        if seen:
            continue
        count = 0
        for j in range(n):
            if codes[j] == curr:
                count += 1
                
        if count > 1:
            result.append((curr, count))
            
    # Sắp xếp kết quả theo mã tăng dần
    result.sort(key=lambda x: x[0])
    return result


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    if not vouchers:
        return []
        
    sorted_codes = sorted([item[0] for item in vouchers])
    result = []
    
    n = len(sorted_codes)
    i = 0
    while i < n:
        curr = sorted_codes[i]
        count = 1
        j = i + 1
        while j < n and sorted_codes[j] == curr:
            count += 1
            j += 1
        if count > 1:
            result.append((curr, count))
        i = j
        
    return result


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        big_vouchers = make_big_vouchers(n)
        
        t1 = timeit.timeit(lambda: find_duplicates_v1(big_vouchers), number=number) * 1000
      
        t2 = timeit.timeit(lambda: find_duplicates_v2(big_vouchers), number=number) * 1000
        
        results.append((n, t1, t2))
    return results