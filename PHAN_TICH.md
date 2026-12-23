# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng | Lựa chọn `1` (chuỗi); không nhập thêm dữ liệu | Mỗi lô một dòng `mã lô \| tên thuốc \| hạn dùng`, xếp hạn dùng tăng dần, cùng hạn thì mã nhỏ hơn đứng trước (kho trống thì không in dòng nào) | Không có lỗi dữ liệu; chỉ xếp trên bản sao nên thứ tự nhập trong kho không đổi |
| 2. Nhập lô mới | Mã lô, tên thuốc, hạn dùng `YYYY-MM-DD` (đều là chuỗi) | `Đã nhập lô L05` | `Lỗi: Mã lô không được để trống`; `Lỗi: Mã lô đã có: L02`; `Lỗi: Tên thuốc không được để trống`; `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`; khi lỗi thì không thêm lô vào kho |
| 3. Xuất lô hết hạn trước | Lựa chọn `3` (chuỗi); không nhập thêm dữ liệu | `Xuất lô L04 (Siro ho, hạn 2026-08-05)` và lô đó bị lấy ra khỏi kho | `Lỗi: Kho trống`; cùng hạn thì xuất lô có mã nhỏ hơn trước |
| 4. Lô đã hết hạn tính đến ngày | Ngày kiểm tra `YYYY-MM-DD` (chuỗi) | Các dòng lô có hạn dùng trước ngày kiểm tra, xếp theo hạn dùng (cùng hạn theo mã); không có thì in `Không có lô hết hạn` | `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`; lô có hạn đúng ngày kiểm tra thì **chưa** tính là hết hạn |
| 5. Thoát | Lựa chọn `5` (chuỗi) | `Còn 3 lô trong kho. Tạm biệt!` và kết thúc chương trình | — |
| Menu chính | Lựa chọn khác `1`–`5` (chuỗi) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Chi tiết kiểm tra dữ liệu

- **Mã lô:** bỏ khoảng trắng hai đầu, chuyển thành chữ hoa. Ví dụ `" l05 "` → `"L05"`. Nếu rỗng thì báo `Mã lô không được để trống`. Nếu trùng mã đã có (so không phân biệt hoa thường, ví dụ `l02` trùng `L02`) thì báo `Mã lô đã có: <mã đã chuẩn hóa>`.
- **Tên thuốc:** bỏ khoảng trắng hai đầu; nếu rỗng thì báo `Tên thuốc không được để trống`.
- **Hạn dùng:** bỏ khoảng trắng hai đầu, phải có đúng 10 ký tự dạng `YYYY-MM-DD` (dấu `-` ở vị trí 4 và 7, các ký tự còn lại là chữ số), năm từ 2020 đến 2040, tháng 01–12, ngày 01–31. Các trường hợp `2027-1-10`, `10/01/2027`, `2027-13-01`, `2027-00-10`, `2027-01-32`, `2019-05-05`, `abcd-ef-gh`, chuỗi rỗng đều báo `Ngày phải có dạng YYYY-MM-DD hợp lệ`.
- **Thứ tự kiểm tra khi nhập lô:** mã lô → trùng mã → tên thuốc → hạn dùng. Chỉ khi tất cả hợp lệ mới thêm `[mã, tên, hạn]` vào cuối `lots`.
- **Hàm nghiệp vụ** báo lỗi bằng `ValueError` với đúng nội dung thông báo; `main.py` bắt lỗi và in `Lỗi: <thông báo>`, sau đó quay lại menu, không dừng chương trình.
- **Cùng hạn dùng:** so theo cặp `(hạn dùng, mã lô)`, nên hạn dùng sớm hơn đứng trước; nếu cùng hạn thì mã nhỏ hơn đứng trước và được xuất trước.
- **Lô đã hết hạn:** dùng `check_date` kiểm tra ngày kiểm tra, sau đó lọc các lô có `hạn dùng < ngày kiểm tra`. Lô có hạn đúng bằng ngày kiểm tra không nằm trong kết quả.
- **Kho trống:** `next_to_sell` báo `Kho trống`; `expired` trên kho trống trả danh sách rỗng nên màn hình in `Không có lô hết hạn`; `sort_by_expiry` trên kho trống trả danh sách rỗng.

## 2. Luồng chương trình

### `main.py`

```text
Bắt đầu
  lots = make_lots()
  Lặp mãi:
    show_menu()
    choice = input("Chọn chức năng (1-5): ")
    Nếu choice == "1":
      rows = sort_by_expiry(lots)
      show_lots(rows)
    Nếu choice == "2":
      đọc code_input, drug_input, date_input
      Thử:
        new_code = add_lot(lots, code_input, drug_input, date_input)
      Nếu ValueError error:
        in "Lỗi: " + error
        quay lại đầu vòng lặp
      in "Đã nhập lô " + new_code
    Nếu choice == "3":
      Thử:
        lot = next_to_sell(lots)
      Nếu ValueError error:
        in "Lỗi: " + error
        quay lại đầu vòng lặp
      in "Xuất lô <mã> (<tên>, hạn <hạn>)"
    Nếu choice == "4":
      Thử:
        today_input = input("Ngày kiểm tra (YYYY-MM-DD): ")
        rows = expired(lots, today_input)
      Nếu ValueError error:
        in "Lỗi: " + error
        quay lại đầu vòng lặp
      Nếu rows rỗng: in "Không có lô hết hạn"
      Ngược lại: show_lots(rows)
    Nếu choice == "5":
      in "Còn <len(lots)> lô trong kho. Tạm biệt!"
      thoát vòng lặp
    Trường hợp khác:
      in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
Kết thúc
```

### `check_date(text)`

1. `date_text = text.strip()`.
2. Nếu độ dài khác 10, hoặc `date_text[4] != "-"`, hoặc `date_text[7] != "-"` → báo lỗi ngày.
3. Tách `year_text = date_text[0:4]`, `month_text = date_text[5:7]`, `day_text = date_text[8:10]`; nếu một trong ba phần không phải toàn chữ số → báo lỗi ngày.
4. Đổi sang số nguyên; nếu năm ngoài `2020..2040`, tháng ngoài `1..12`, ngày ngoài `1..31` → báo lỗi ngày.
5. Trả về `date_text`.

### `add_lot(lots, code, drug, date_text)`

1. Chuẩn hóa mã: `lot_code = code.strip().upper()`.
2. Nếu `lot_code == ""` → `ValueError("Mã lô không được để trống")`.
3. Duyệt từng lô trong `lots`; nếu mã đã có (không phân biệt hoa thường) → `ValueError("Mã lô đã có: " + lot_code)`.
4. `drug_name = drug.strip()`; nếu rỗng → `ValueError("Tên thuốc không được để trống")`.
5. `expiry = check_date(date_text)`.
6. Thêm `[lot_code, drug_name, expiry]` vào cuối `lots`, trả về `lot_code`.

### `sort_by_expiry(lots)`

1. `result = lots[:]` để tạo bản sao, không sửa danh sách gốc.
2. Với `i` từ `1` đến `len(result) - 1`:
   - `key = result[i]`, `j = i - 1`.
   - Trong khi `j >= 0` và lô `result[j]` đứng sau `key` (hạn lớn hơn, hoặc cùng hạn nhưng mã lớn hơn):
     - `result[j + 1] = result[j]` (dời sang phải).
     - `j = j - 1`.
   - Đặt `result[j + 1] = key`.
3. Trả về `result`.

Không dùng `sort()` hay `sorted()`.

### `next_to_sell(lots)`

1. Nếu `len(lots) == 0` → `ValueError("Kho trống")`.
2. Gán `first_index = 0`; duyệt `i` từ `1` đến `len(lots) - 1`:
   - Nếu lô `lots[i]` có hạn sớm hơn, hoặc cùng hạn nhưng mã nhỏ hơn lô `lots[first_index]` thì `first_index = i`.
3. `return lots.pop(first_index)`.

### `expired(lots, today_text)`

1. `today = check_date(today_text)`.
2. `rows = sort_by_expiry(lots)`.
3. Tạo `result = []`; duyệt từng lô trong `rows`, nếu `lot[2] < today` thì thêm vào `result`.
4. Trả về `result`.

## 3. So sánh ngày dạng chuỗi

- Chuỗi `YYYY-MM-DD` có độ dài cố định 10 ký tự và các phần được xếp từ **quan trọng nhất đến ít quan trọng nhất**: năm (4 ký tự) → tháng (2 ký tự) → ngày (2 ký tự). Vì mỗi phần đều có số chữ số cố định và nằm đúng vị trí, so sánh chuỗi theo thứ tự từ điển (từng ký tự từ trái sang phải) cho cùng kết quả với so sánh ngày theo thời gian.
- Ví dụ `YYYY-MM-DD`: `"2026-08-05" < "2026-11-30"` vì cùng năm `2026`, so tháng `"08" < "11"`; `"2026-11-30" < "2027-01-10"` vì năm `"2026" < "2027"`. Kết quả này đúng với thứ tự thời gian.
- Chuỗi `DD/MM/YYYY` thì phần **ngày** đứng đầu nên thứ tự từ điển ưu tiên ngày trước, trong khi thời gian phải ưu tiên năm rồi mới đến tháng, ngày. Vì vậy so sánh chuỗi sẽ sai.
- Ví dụ `DD/MM/YYYY`: `"01/12/2026"` (ngày 1 tháng 12 năm 2026) và `"15/03/2026"` (ngày 15 tháng 3 năm 2026). So sánh chuỗi thấy ký tự đầu `'0' < '1'` nên xếp `"01/12/2026"` đứng trước `"15/03/2026"`, trong khi thực tế tháng 12 năm 2026 lại sau tháng 3 năm 2026. Đây chính là lỗi của bản thử nghiệm cũ.

## 4. Insertion sort: giải thuật, lưu đồ, số phép so sánh

### Giải thuật từng bước

Insertion sort xem phần đầu danh sách là đoạn đã xếp và lần lượt chèn từng phần tử tiếp theo vào đúng vị trí trong đoạn đó.

1. Sao chép danh sách: `result = lots[:]`.
2. Đặt `i = 1`.
3. Nếu `i >= len(result)` thì kết thúc, trả về `result`.
4. Lấy `key = result[i]`; đặt `j = i - 1`.
5. Nếu `j >= 0` và lô `result[j]` đứng sau `key` theo khóa `(hạn dùng, mã lô)`:
   - Gán `result[j + 1] = result[j]`.
   - Giảm `j` đi 1.
   - Quay lại bước 5.
6. Gán `result[j + 1] = key` (chèn `key` vào chỗ trống).
7. Tăng `i` lên 1 và quay lại bước 3.

### Lưu đồ

```text
        Bắt đầu
           |
           v
  result = lots[:] ; i = 1
           |
           v
   +------------------+
   | i < len(result)? |---- Không ----> Trả về result ----> Kết thúc
   +------------------+
           | Có
           v
  key = result[i] ; j = i - 1
           |
           v
   +--------------------------------------+
   | j >= 0 và result[j] đứng sau key ?   |---- Không ----> result[j+1] = key
   +--------------------------------------+                       |
           | Có                                                  v
           v                                             i = i + 1
  result[j+1] = result[j]                                        |
  j = j - 1                                                      |
           |                                                     |
           +---- quay lại điều kiện j >= 0 ...                  |
                                                                 |
           +-----------------------------------------------------+
```

### Ví dụ chạy tay trên 4 lô mẫu

Ban đầu: `[L01 2027-03-15, L02 2026-11-30, L03 2027-01-10, L04 2026-08-05]`.

- `i = 1`, `key = L02 (2026-11-30)`: so với `L01 (2027-03-15)` → `L01` lớn hơn nên dời sang phải; hết phần tử bên trái → chèn `L02` vào đầu. Kết quả `[L02, L01, L03, L04]`, **1 phép so sánh**.
- `i = 2`, `key = L03 (2027-01-10)`: so với `L01 (2027-03-15)` → dời `L01`; so với `L02 (2026-11-30)` → nhỏ hơn nên dừng; chèn sau `L02`. Kết quả `[L02, L03, L01, L04]`, **2 phép so sánh**.
- `i = 3`, `key = L04 (2026-08-05)`: so với `L01` → dời; so với `L03` → dời; so với `L02` → dời; hết phần tử bên trái → chèn vào đầu. Kết quả `[L04, L02, L03, L01]`, **3 phép so sánh**.
- Tổng: `1 + 2 + 3 = 6` phép so sánh.

### Số phép so sánh

Mỗi lần kiểm tra điều kiện trong vòng `while` (khi `j >= 0`) là một phép so sánh khóa; lần so sánh cuối làm vòng lặp dừng cũng được tính.

- **Danh sách đã xếp (độ dài `n`):** mỗi `i` từ `1` đến `n - 1` chỉ so sánh `key` với phần tử liền trước một lần rồi dừng, không có lần dời nào. Tổng số phép so sánh là `n - 1` (với 4 lô mẫu đã xếp thì là 3 phép). Độ phức tạp `O(n)`.
- **Danh sách gần xếp xong (Bẫy 5 – 3.001 lô):** 3.000 lô đầu đã theo hạn dùng nên tốn `2.999` phép so sánh. Lô thứ 3.001 là `L99999` có hạn `2026-01-01`, sớm nhất, nên được chèn ngược về đầu: nó so với đủ 3.000 lô phía trước (gồm cả lần so với `L00000` cùng hạn nhưng mã nhỏ hơn làm vòng lặp dừng) → `3.000` phép. Tổng cộng `2.999 + 3.000 = 5.999` phép so sánh, xấp xỉ `2n - 3`, tức `O(n)`; với dữ liệu gần xếp, Insertion sort chạy rất nhanh (dưới 1 giây).
- **Danh sách xếp ngược (độ dài `n`):** phần tử thứ `i` phải so sánh và dời qua toàn bộ `i` phần tử đứng trước nó. Tổng số phép so sánh là `1 + 2 + ... + (n - 1) = n(n - 1)/2`. Với 4 lô xếp ngược là `6` phép; đây là trường hợp xấu nhất, độ phức tạp `O(n²)`.
- Bộ nhớ phụ `O(n)` để lưu bản sao danh sách; danh sách gốc `lots` không bị thay đổi.
