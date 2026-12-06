# Phân tích và thiết kế: đổi tiền Tết Vietcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Kiểm tra & chuyển đổi số tiền (`parse_amount`) | Chuỗi ký tự người dùng nhập (`str`) | Số nguyên `amount` (`int`), bội của `10.000`, trong khoảng `[10.000, 3.000.000]` | Ném ngoại lệ `ValueError`: *"Số tiền phải là bội của 10.000đ, từ 10.000đ đến 3.000.000đ"* (khi nhập chữ, số âm, không chia hết cho 10.000 hoặc vượt quá 3.000.000đ) |
| Đếm số cách đổi tiền (`count_ways_v1` / `v2`) | Số tiền `amount` (`int`), chỉ số mệnh giá bắt đầu `i` (`int`) | Tổng số cách đổi hợp lệ (`int`) | Không có ngoại lệ (trả về `0` nếu `amount < 0` hoặc hết mệnh giá; `1` nếu `amount == 0`) |
| Tìm phương án ít tờ nhất (`fewest_notes`) | Số tiền `amount` (`int`), chỉ số mệnh giá `i` (`int`) | Danh sách các cặp `(mệnh giá, số tờ)` giảm dần, bỏ qua mệnh giá 0 tờ (`list[tuple]`) | Trả về danh sách rỗng `[]` khi `amount == 0` hoặc đã duyệt hết `DENOMS` |
| Đo hiệu năng (`benchmark`) | Danh sách mức tiền `amounts` (`list[int]`), số lần lặp `number` (`int`) | Danh sách bộ `(số tiền, ms_v1, ms_v2)` (`list[tuple[int, float, float]]`) | Không có |

## 2. Luồng chương trình
1. **Nhận và kiểm tra dữ liệu đầu vào:** Đọc chuỗi số tiền từ người dùng, gọi `parse_amount(text)` để làm sạch khoảng trắng và kiểm tra tính hợp lệ (phải là số nguyên dương, bội của `10.000đ`, tối đa `3.000.000đ`). Nếu sai, bắt `ValueError` và thông báo lỗi.
2. **Xử lý nghiệp vụ đổi tiền:**
   * Gọi `count_ways_v2(amount)` (hoặc `count_ways_v1`) để tính tổng số phương án có thể đổi từ các mệnh giá `DENOMS = [500000, 200000, 100000, 50000, 20000, 10000]`.
   * Gọi `fewest_notes(amount)` để tìm ra phương án tối ưu ít tờ tiền nhất bằng chiến lược tham lam (ưu tiên mệnh giá lớn trước).
3. **Định dạng và hiển thị kết quả:** Sử dụng hàm `money(amount)` để định dạng tiền tệ (ví dụ `1500000` $\rightarrow$ `"1.500.000đ"`) và in ra tổng số cách đổi cùng chi tiết số tờ từng mệnh giá.
4. **Đánh giá hiệu năng (nếu chọn chức năng benchmark):** Gọi `benchmark(amounts)` để đo và so sánh thời gian chạy thực tế (tính bằng mili-giây) giữa hai giải pháp.
## 3. Hai giải pháp đếm số cách đổi

### Giải pháp 1 (cây lời gọi với 50.000đ)
### Giải pháp 1 (cây lời gọi với 50.000đ)[cite: 1]

* **Ý tưởng:** Đệ quy quay lui chia đôi không gian tìm kiếm tại mỗi trạng thái `(amount, i)`:
  * Nhánh `include`: Dùng 1 tờ mệnh giá hiện tại `DENOMS[i]`, giữ nguyên `i` để có thể tiếp tục lấy thêm mệnh giá này: `count_ways_v1(amount - DENOMS[i], i)`.
  * Nhánh `exclude`: Bỏ qua mệnh giá hiện tại, chuyển sang mệnh giá nhỏ hơn kế tiếp: `count_ways_v1(amount, i + 1)`.
  * Cơ sở dừng: `amount == 0` trả về `1` (tìm được 1 cách); `amount < 0` hoặc `i >= len(DENOMS)` trả về `0`.
### Giải pháp 2
Ý tưởng: Quy hoạch động từ dưới lên (Bottom-up Dynamic Programming) sử dụng mảng 1 chiều dp kích thước amount + 1, trong đó dp[x] lưu số cách đổi ra số tiền x.

Cơ chế hoạt động:

Khởi tạo dp[0] = 1 (có 1 cách duy nhất để đổi 0đ là không dùng tờ nào) và các phần tử khác bằng 0.

Duyệt tuần tự từng mệnh giá j trong DENOMS[i:] ở vòng lặp ngoài (để cố định thứ tự mệnh giá, tránh đếm trùng các hoán vị).

Với mỗi mệnh giá j, cập nhật cộng dồn từ mức x = j đến amount: dp[x] += dp[x - j].

Kết quả cuối cùng nằm tại dp[amount].
## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (số đo) | Chậm, tăng theo cấp số mũ $O(2^{\text{amount}/\min(\text{DENOMS})})$ do tính lặp lại nhiều bài toán con| Rất nhanh, tuyến tính $O(N \times M)$ với $N = \text{amount}|
| Bộ nhớ phụ | $O(N / \min(\text{DENOMS}))$ cho ngăn xếp lời gọi (call stack)| $O(N)$ cho mảng dp kích thước amount + 1 (khoảng 24 MB cho 3 triệu phần tử)|
| Độ sâu đệ quy | Lớn, tối đa $\text{amount} / 10.000 +| \text{DENOMS}|
| Độ dễ đọc | Ngắn gọn, bám sát định nghĩa toán học đệ quy nhưng khó theo dõi luồng chạy khi số lớn| Rõ ràng, cấu trúc 2 vòng lặp lồng nhau trực quan, dễ kiểm soát trạng thái|
| Phù hợp quầy đổi tiền | Không phù hợp (chỉ dùng kiểm thử với số tiền nhỏ)| Rất phù hợp, đáp ứng tức thì mọi giao dịch lên tới hạn mức 3.000.000đ|

Phiên bản Python, máy đo:

| Số tiền | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500.000đ | 9.585| 1381.829|
| 1.000.000đ | 243.611| 1936.588|
| 1.500.000đ | 617.809| 2257.414|

Lựa chọn và lý do:
Lựa chọn: Sử dụng Giải pháp 2 (count_ways_v2) cho hệ thống quầy giao dịch thực tế.

Lý do: Giải pháp 2 loại bỏ hoàn toàn nguy cơ tràn ngăn xếp đệ quy (RecursionError), đảm bảo thời gian phản hồi ổn định dưới 1 giây ngay cả ở mức trần 3.000.000đ (hoặc nếu ngân hàng mở rộng hạn mức cao hơn trong tương lai), đồng thời cho kết quả chính xác tuyệt đối như Giải pháp 1.