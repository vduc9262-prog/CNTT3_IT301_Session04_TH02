# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng                      | Dữ liệu nhập (kiểu)            | Kết quả in ra khi hợp lệ                                                                             | Thông báo trong các bẫy                                                                                                                                    |
| -------------------------------- | ---------------------------------- | -------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Nhập tiền gửi & lãi suất | Tiền gửi (str), Lãi suất (str) | `Đã lưu: gửi 100.000.000đ, lãi 6.50%/năm.`                                                      | `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`    |
| 2. Số dư sau n tháng          | Số tháng (str, 1–600)           | `Sau 12 tháng: 106.697.178đ`                                                                         | `Chưa nhập tiền gửi và lãi suất (chức năng 1).Lỗi: Số tháng phải là số nguyên từ 1 đến 600`                                               |
| 3. Số tháng đạt mục tiêu   | Số tiền mục tiêu (str)         | `Cần 34 tháng để đạt 120.000.000đ.`                                                             | `Chưa nhập...Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu``Lỗi: Cần hơn 600 tháng để đạt mục tiêuLỗi: Số tiền phải là...` |
| 4. Bảng số dư cuối năm      | Số năm (str, 1–50)              | `Năm 1: ...Năm 2: ...``Năm 3: 121.467.143đ`                                                      | `Chưa nhập...Lỗi: Số năm phải là số nguyên từ 1 đến 50`                                                                                          |
| Menu                             | Lựa chọn 1–5                    | Gọi chức năng tương ứng; chọn 5 in `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`                                                                                             |

## 2. Luồng chương trình

```
main():
    principal = None, rate_bp = None
    lặp:
        in menu
        đọc choice
        nếu "1":
            nhập tiền + lãi suy ra parse suy ra  lưu principal, rate_bp
        nếu "2"/"3"/"4":
            nếu chưa nhập suy ra  in "Chưa nhập..."
            else suy ra  gọi hàm tương ứng, in kết quả
        nếu "5" suy ra  in lời cảm ơn, dừng
        khác suy ra  in lựa chọn không hợp lệ
        bắt ValueError suy ra  in "Lỗi: ..."
```

## 3. Ba hàm đệ quy

| Hàm            | Trường hợp cơ sở                 | Bước đệ quy                                            | Vì sao dừng                                                                |
| --------------- | ------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------------------------------- |
| balance_after   | months == 0  trả về principal      | balance_after(..., months-1) rồi cộng lãi tháng cuối  | months giảm dần về 0                                                      |
| months_to_reach | principal >= target  trả về months | Cộng lãi, gọi tiếp với months+1                       | Đạt target, hoặc interest==0 (báo lỗi), hoặc months >= 600 (báo lỗi) |
| yearly_table    | years == 0  trả về []              | yearly_table(..., years-1) + [balance sau years*12 tháng] | years giảm dần về 0                                                       |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

- `months_to_reach` tối đa cần **600 tầng gọi** (khi gần đạt 600 tháng).
- Python mặc định chỉ cho khoảng 1000 tầng đệ quy. Giới hạn 600 tháng giúp chắc chắn không bị `RecursionError`.
- Khi lãi suất = 0% hoặc quá nhỏ khiến lãi tháng = 0, hàm phát hiện ngay và báo lỗi, không gọi đệ quy tiếp ->  tránh vòng lặp vô hạn.
