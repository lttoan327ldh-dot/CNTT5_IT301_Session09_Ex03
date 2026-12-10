# PHÂN TÍCH – TH03: CellphoneS Pre-order CLI

Danh sách đặt cọc là **danh sách liên kết đơn** có `head`, `tail` (không có `size`). Vị trí người dùng nhập đếm từ 1, chỉ số trong lớp đếm từ 0 (`chỉ số = vị trí - 1`).

## 1. Input / Output

| Chức năng | Đầu vào | Kết quả thường | Kết quả trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Lựa chọn menu phụ (`str`): `1` toàn bộ, `2` một trang; với `2` nhập thêm "Từ vị trí" (`str`) | `1`: in `to_text()` rồi `Tổng: <n> khách`. `2`: in tối đa 3 dòng `<vị trí>. <mã>` | Bẫy 3 (trang cuối): từ vị trí `n-1` chỉ in 2 khách (ví dụ từ 4 trong 5 khách: `4. KH104`, `5. KH105`). Bẫy 4: vị trí `0`, quá `n` hoặc không phải số → `Lỗi: Vị trí phải từ 1 đến <n>` / `Lỗi: Vị trí phải là số nguyên`. Bẫy 5: menu phụ sai → `Lựa chọn không hợp lệ.`; danh sách trống khi xem trang → `Lỗi: Danh sách đặt cọc đang trống` |
| 2. Khách đặt cọc | Mã khách (`str`) | `Đã nhận cọc của KH106, vị trí 6.` (mã được `strip()` và `upper()`, nên `kh106` → `KH106`) | Bẫy 5: sai dạng (`K12`, `KH12`, `KH1234`, `KHabc`, rỗng) → `Lỗi: Mã khách phải có dạng KH và 3 chữ số`; trùng mã → `Lỗi: Khách KH102 đã có trong danh sách`. Bẫy 2: danh sách rỗng, khách mới là vị trí 1 và vừa là head vừa là tail |
| 3. Chèn khách ưu tiên | Mã khách (`str`), vị trí (`str`) | `Đã chèn KH200 vào vị trí 1.` | Kiểm tra **mã trước, vị trí sau** (mã sai/trùng báo lỗi mã dù vị trí cũng sai). Bẫy 1: vị trí `n+1` chèn vào cuối và cập nhật `tail`. Bẫy 2: vị trí `1` đổi `head`; danh sách rỗng thì node mới là cả head và tail. Bẫy 4: vị trí `0`, `n+2`, `a` → `Lỗi: Vị trí phải từ 1 đến <n+1>` (giới hạn tính theo số khách hiện tại) / `Lỗi: Vị trí phải là số nguyên` |
| 4. Hủy suất theo vị trí | Vị trí (`str`) | `Đã hủy suất của KH201 (vị trí 8).` | Bẫy 1: hủy vị trí `n` → `tail` lùi về node trước. Bẫy 2: hủy vị trí `1` → `head` dời sang node sau; hủy node duy nhất → `head = tail = None`. Bẫy 4: `0`, quá `n`, `1.5` → thông báo lỗi vị trí như trên. Bẫy 5: danh sách trống → `Lỗi: Danh sách đặt cọc đang trống` |
| 5. Thoát | Không | `Đã lưu danh sách đặt cọc. Tạm biệt!` rồi kết thúc | — |
| Menu chính sai | Bất kỳ chuỗi khác `1`–`5` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu | Chương trình không dừng |

Các hàm nghiệp vụ (`deposit`, `prioritize`, `cancel_at`, `page`) trả về dữ liệu hoặc ném `ValueError`; **`main.py` mới là nơi gọi `input()`/`print()`** và in `Lỗi: <thông báo>` khi bắt `ValueError`, nên chương trình không dừng vì lỗi dữ liệu.

### Luồng chương trình (`main.py`)

```
customers = make_list()
lặp mãi:
    in menu chính
    đọc choice
    nếu choice == "5": in lời chào, thoát vòng lặp
    thử:
        "1": đọc cách xem
             "1" -> in to_text() và "Tổng: n khách"
             "2" -> đọc vị trí bắt đầu, in từng cặp (vị trí, mã) của page()
             khác -> in "Lựa chọn không hợp lệ."
        "2": deposit(đọc mã)                  -> in "Đã nhận cọc của ..."
        "3": prioritize(đọc mã, đọc vị trí)   -> in "Đã chèn ..."
        "4": cancel_at(đọc vị trí)            -> in "Đã hủy suất của ..."
        khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
    bắt ValueError: in "Lỗi: " + thông báo   (rồi quay lại đầu vòng lặp)
```

Thứ tự kiểm tra trong `prioritize`: `check_code` (dạng mã, rồi trùng mã) → đếm `n = count()` → `parse_position(text, n + 1)` → `insert_at(vị trí - 1, mã)`.

## 2. Sơ đồ con trỏ

Danh sách mẫu (n = 5): `head -> KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None`, `tail = KH105`. `X` là node mới.

**a) Chèn vào vị trí 1** (chỉ số 0): đổi `X.next` và `head`; `tail` không đổi.
```
Trước:  head -> 101 -> 102 -> ... -> 105 <- tail
Bước 1: X.next = head            X -> 101 -> ...
Bước 2: head = X
Sau:    head -> X -> 101 -> 102 -> ... -> 105 <- tail
```
(Danh sách rỗng: sau khi đặt `head = X` thì gán thêm `tail = X`.)

**b) Chèn vào giữa, ví dụ vị trí 3** (sau node vị trí 2 là KH102): đổi `X.next` rồi `KH102.next`; `head`, `tail` không đổi.
```
Trước:  101 -> 102 -> 103 -> 104 -> 105
Bước 1: X.next = KH102.next      (X -> 103)
Bước 2: KH102.next = X
Sau:    101 -> 102 -> X -> 103 -> 104 -> 105
```
Phải nối `X.next` **trước** rồi mới sửa `KH102.next`; làm ngược lại thì mất liên kết tới phần đuôi.

**c) Chèn vào vị trí n + 1 = 6** (sau tail): node `previous` chính là `tail = KH105`.
```
Trước:  ... -> 104 -> 105 -> None      tail = 105
Bước 1: X.next = KH105.next      (X -> None)
Bước 2: KH105.next = X
Bước 3: tail = X                 (previous là tail nên tail dời sang X)
Sau:    ... -> 104 -> 105 -> X -> None  tail = X
```

**d) Hủy vị trí n = 5** (node cuối KH105): `previous` = KH104.
```
Trước:  ... -> 103 -> 104 -> 105 -> None   tail = 105
Bước 1: KH104.next = KH105.next  (= None)
Bước 2: tail = KH104             (vì node bị xóa là tail)
Sau:    ... -> 103 -> 104 -> None          tail = 104
```
Nếu không lùi `tail` thì `tail` vẫn trỏ vào KH105 đã bị gỡ, và lần `add_last` sau sẽ nối vào node đã mất → danh sách hỏng (đúng lỗi của bản đầu).

**e) Hủy vị trí 1:** `head = head.next`; nếu `head` thành `None` (đã xóa node duy nhất) thì đặt `tail = None`.

## 3. Chi phí

Số node phải đi qua với vị trí `k` (đếm từ 1), `n` là số khách:

| Thao tác | Node cần đứng tới | Số node đi qua |
|---|---|---|
| `get` vị trí `k` | node thứ `k` | `k` node (`k - 1` bước `next`) |
| `insert_at` vị trí `k` | node thứ `k - 1` (đứng trước chỗ chèn) | `k - 1` node (`k = 1`: không đi qua node nào, chỉ sửa `head`) |
| `remove_at` vị trí `k` | node thứ `k - 1` | `k - 1` node (`k = 1`: không đi qua node nào) |

| Hàm | Big-O thời gian | Giải thích |
|---|---|---|
| `get(index)` | O(k), xấu nhất O(n) | Phải đi từ `head` qua `index` liên kết |
| `insert_at(index, value)` | O(k), xấu nhất O(n); chèn ở đầu O(1) | Đi tới node đứng trước rồi sửa 2 liên kết (O(1)) |
| `remove_at(index)` | O(k), xấu nhất O(n); xóa ở đầu O(1) | Tương tự `insert_at` |
| `page(start)` | O(start + 3) = O(n) | Đi `start - 1` bước rồi lấy tối đa 3 node; hàm còn gọi `count()` O(n) để kiểm tra giới hạn |
| `add_last` | O(1) | Có `tail`, không cần duyệt |
| `count` | O(n) | Duyệt cả danh sách |

Lưu ý: các hàm nghiệp vụ (`prioritize`, `cancel_at`, `page`) gọi thêm `count()` để in đúng giới hạn "từ 1 đến n", nên mỗi thao tác tổng thể là O(n).

**So với list Python khi chèn ở vị trí 1:**
- Danh sách liên kết: chỉ tạo node mới, `X.next = head`, `head = X` → **O(1)**, không dời phần tử nào.
- `list.insert(0, x)`: phải **dời toàn bộ n phần tử sang phải một ô** → **O(n)**.
- Đổi lại, truy cập theo chỉ số: list Python O(1), danh sách liên kết O(k).
