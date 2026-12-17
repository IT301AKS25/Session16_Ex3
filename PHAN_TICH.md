# PHÂN TÍCH VÀ THIẾT KẾ: ĐƠN THUỐC AN KHANG

## 1. Input / Output

| Chức năng               | Input                      | Output khi thành công     | Trường hợp lỗi                                 |
| ----------------------- | -------------------------- | ------------------------- | ---------------------------------------------- |
| Tạo đơn                 | Số điện thoại, chuỗi thuốc | Mã đơn DTxxxx             | Số điện thoại sai; thuốc sai dạng; thuốc trùng |
| Tra cứu danh sách       | Số điện thoại              | Danh sách mã đơn          | Khách chưa có đơn                              |
| Tra cứu thuốc mua nhiều | Số điện thoại              | Mã thuốc và tổng số lượng | Khách chưa có đơn                              |
| Hủy đơn                 | Mã đơn                     | Số điện thoại khách       | Không có đơn                                   |
| Thoát                   | Lựa chọn 4                 | Thông báo tạm biệt        | Không có                                       |

### Các bẫy dữ liệu

- Số điện thoại phải có đúng 10 chữ số và bắt đầu bằng 0.
- Mã thuốc dài 2-8 ký tự, chỉ gồm chữ và số.
- Số lượng từ 1 đến 10.
- Thuốc trùng không phân biệt chữ hoa, chữ thường.
- Dòng thuốc rỗng hoặc thiếu ký tự x đều không hợp lệ.
- Đơn lỗi không làm tăng mã đơn.
- Hủy hết đơn phải xóa khóa khách khỏi by_phone.
- Hủy lại đơn đã hủy phải báo không có đơn.

## 2. Luồng chương trình

1. Gọi make_book() tạo sổ đơn mẫu.
2. Hiển thị menu chính.
3. Người dùng chọn chức năng:
   - 1: Nhập số điện thoại và danh sách thuốc.
     - Kiểm tra số điện thoại.
     - Gọi parse_items() kiểm tra thuốc.
     - Nếu hợp lệ, cấp mã đơn và lưu vào hai dict.
   - 2: Nhập số điện thoại.
     - Chọn danh sách đơn hoặc thuốc mua nhiều nhất.
   - 3: Nhập mã đơn và hủy đơn.
   - 4: Kết thúc chương trình.
4. Nếu xảy ra lỗi, in thông báo và quay lại menu.
5. Tiếp tục cho đến khi chọn 4.

## 3. Cấu trúc dữ liệu

### Dict orders

Lưu thông tin đơn theo mã đơn.

Ví dụ:

{
"DT0001": {
"phone": "0912345678",
"items": [("PARA", 2), ("VITC", 1)]
}
}

### Dict by_phone

Lưu danh sách mã đơn theo số điện thoại.

Ví dụ:

{
"0912345678": ["DT0001", "DT0003"],
"0987654321": ["DT0002"]
}

### Set seen

Dùng để kiểm tra thuốc trùng trong một đơn.

Mã thuốc được chuyển thành chữ hoa trước khi kiểm tra.

## 4. Hai dict sau từng thao tác

### Ban đầu

orders:

- DT0001: 0912345678 - PARA x2, VITC x1
- DT0002: 0987654321 - AMOX x1
- DT0003: 0912345678 - VITC x3

by_phone:

- 0912345678: [DT0001, DT0003]
- 0987654321: [DT0002]

next = 4

### Tra cứu khách 0912345678

Không thay đổi dữ liệu.

Kết quả:

- Các đơn: DT0001, DT0003
- Mua nhiều nhất: VITC (4)

### Nhập đơn bị trùng thuốc

PARA x1, VITC x2, para x3

Báo lỗi: Thuốc lặp trong đơn: PARA

Hai dict không thay đổi, next vẫn bằng 4.

### Nhập đơn sai định dạng

AMOX 2

Báo lỗi: Dòng thuốc sai dạng: AMOX 2

Hai dict không thay đổi, next vẫn bằng 4.

### Tạo đơn hợp lệ tiếp theo

0987654321 - AMOX x2

orders:

- DT0001: PARA x2, VITC x1
- DT0002: AMOX x1
- DT0003: VITC x3
- DT0004: AMOX x2

by_phone:

- 0912345678: [DT0001, DT0003]
- 0987654321: [DT0002, DT0004]

next = 5

### Hủy DT0001

orders:

- DT0002
- DT0003
- DT0004

by_phone:

- 0912345678: [DT0003]
- 0987654321: [DT0002, DT0004]

### Hủy hết đơn của khách 0912345678

orders không còn DT0003.

by_phone:

- 0987654321: [DT0002, DT0004]

Khách 0912345678 không còn khóa trong by_phone.

## 5. Vì sao tạo mã đơn sau khi kiểm tra dữ liệu?

Nếu cấp mã trước khi kiểm tra, đơn sai sẽ làm mã đơn bị nhảy.

Ví dụ:

- Đơn hợp lệ: DT0001.
- Đơn sai: DT0002 bị bỏ trống.
- Đơn hợp lệ tiếp theo: DT0003.

Điều này khiến mã đơn không liên tục.

Vì vậy phải kiểm tra số điện thoại và danh sách thuốc trước, sau đó mới cấp mã và tăng biến next.

## 6. Phân tích Big-O

| Thao tác                       | Độ phức tạp trung bình |
| ------------------------------ | ---------------------- |
| Tra cứu khách trong by_phone   | O(1)                   |
| Lấy danh sách mã đơn của khách | O(k)                   |
| Tính thuốc mua nhiều nhất      | O(k × m)               |
| Tra cứu đơn trong orders       | O(1)                   |
| Kiểm tra thuốc trùng bằng set  | O(1) mỗi lần kiểm tra  |

Trong đó:

- k: Số đơn của một khách.
- m: Số loại thuốc trung bình trong một đơn.

Nếu dùng list chứa toàn bộ đơn, việc tìm đơn của khách cần duyệt O(n).

Sử dụng dict by_phone giúp truy cập trực tiếp danh sách đơn của khách trong O(1) trung bình, không phải duyệt toàn bộ 30.000 đơn.
