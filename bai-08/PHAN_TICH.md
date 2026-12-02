# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô | Phím 1/2 (int), k nếu chọn 2 (int) | Danh sách STT. Mã | Giá trịk + Tổng: <n> voucher, giá trị <tổng>k | k <= 0: Lỗi: Số voucher phải là số nguyên dương; Lô rỗng: Lô voucher đang trống. |
| 2. Phát thêm | Mã (str), Giá trị (int) | Đã phát <MÃ> trị giá <giá_trị>k. Lô có <n> voucher. | Sai mã/giá trị: Báo lỗi theo docstring issue |
| 3. Kiểm trùng | Phím 1/2 (int) | Mã trùng: LZ3M9P0B (2 lần), LZ8K2Q1A (3 lần) | Không trùng: Không có mã trùng. |
| 4. Đo so sánh | Không | Bảng thời gian thực thi tại n = 1000, 2000, 4000 | Không |
| 5. Thoát | Không | Đã khóa lô voucher. Tạm biệt! | Không |
| Menu chung | Chọn số sai (int/str) | Chọn 1-5 theo menu | Lựa chọn không hợp lệ. (menu phụ) / Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. (menu chính) |

## 2. Luồng chương trình
1. Vòng lặp while True hiển thị Menu chính (1-5).
2. Nhập lựa chọn menu chính:
   - Chọn 1 (Xem lô): Chọn xem (1) Toàn bộ hoặc (2) k mã gần nhất. Kiểm tra k > 0. In danh sách và tổng.
   - Chọn 2 (Phát thêm): Nhập mã và giá trị. Validate mã (8 ký tự, bắt đầu bằng LZ) và giá trị (10, 20, 50, 100). Thêm vào danh sách.
   - Chọn 3 (Kiểm trùng): Chọn giải pháp (1 hoặc 2). Gọi hàm tương ứng và in kết quả mã trùng tăng dần.
   - Chọn 4 (Đo so sánh): Chạy hàm benchmark() dùng timeit đo n = 1000, 2000, 4000. In bảng thời gian.
   - Chọn 5 (Thoát): In thông báo và break dừng chương trình.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1
Ý tưởng: Dùng 2 vòng lặp lồng nhau (Brute-force). Với mỗi mã, duyệt toàn bộ lô để đếm số lần xuất hiện.
Minh họa với [A, B, A]:
- Xét A (vị trí 0): đếm trong danh sách thấy 2 lần A.
- Xét B (vị trí 1): đếm trong danh sách thấy 1 lần B.
- Xét A (vị trí 2): đã xử lý ở vị trí 0 nên bỏ qua.
Mã giả:
Tạo list ket_qua
Vòng lặp i từ 0 đến len(vouchers)-1:
    Mã curr = vouchers[i]
    Nếu curr xuất hiện trước i: Tiếp tục
    Đếm count của curr trong vouchers
    Nếu count > 1: Thêm (curr, count) vào ket_qua
Sắp xếp ket_qua theo mã tăng dần và trả về

### Giải pháp 2
Ý tưởng: Tạo bản sao lô voucher rồi sắp xếp theo mã (Sort-based), duyệt 1 lần đếm các mã trùng liên tiếp.
Minh họa với [A, B, A] -> Sắp xếp thành [A, A, B]:
- Duyệt tuyến tính: thấy 2 mã A đứng liền nhau -> đếm được 2 lần A.
- Mã B đứng 1 mình -> bỏ qua.
Mã giả:
Tạo arr = copy(vouchers) và Sắp xếp arr theo mã tăng dần
Tạo list ket_qua
Duyệt qua arr, gộp các mã giống nhau đứng cạnh nhau và đếm số lượng count
Nếu count > 1: Thêm (mã, count) vào ket_qua
Trả về ket_qua

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) (Chậm) | O(n log n) (Nhanh) |
| Bộ nhớ phụ | O(n) | O(n) |
| Độ dễ đọc | Dễ | Trung bình |
| Dễ bảo trì | Dễ | Dễ |
| Phù hợp lô 200.000 mã | Không (mất nhiều giờ) | Có (khoảng 2 giây) |

Phiên bản Python: 3.10 | Máy đo: Core i5 / 16GB RAM

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 20.0 | 0.2 |
| 2.000 | 78.7 (x3.9) | 0.4 (x2.0) |
| 4.000 | 313.4 (x4.0) | 0.7 (x2.0) |

Lựa chọn và lý do: chọn Giải pháp 2 vì độ phức tạp O(N log N) giúp xử lý 200.000 mã chỉ trong khoảng 2 giây, kịp giờ mở bán 11.11, trong khi Giải pháp 1 O(N^2) bị treo và chạy không xong.
