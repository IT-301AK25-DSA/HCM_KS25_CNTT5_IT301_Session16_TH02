"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    date_text = text.strip()
    # Phải có đúng 10 ký tự và đúng vị trí hai dấu gạch ngang
    if len(date_text) != 10 or date_text[4] != "-" or date_text[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year_text = date_text[0:4]
    month_text = date_text[5:7]
    day_text = date_text[8:10]
    # Các phần năm, tháng, ngày đều phải là chữ số
    if not year_text.isdigit() or not month_text.isdigit() or not day_text.isdigit():
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year = int(year_text)
    month = int(month_text)
    day = int(day_text)
    if year < 2020 or year > 2040 or month < 1 or month > 12 or day < 1 or day > 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return date_text


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    lot_code = code.strip().upper()
    if lot_code == "":
        raise ValueError("Mã lô không được để trống")

    # Kiểm tra trùng mã, không phân biệt hoa thường
    for lot in lots:
        if lot[0].upper() == lot_code:
            raise ValueError(f"Mã lô đã có: {lot_code}")

    drug_name = drug.strip()
    if drug_name == "":
        raise ValueError("Tên thuốc không được để trống")

    expiry = check_date(date_text)
    lots.append([lot_code, drug_name, expiry])
    return lot_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    result = lots[:]
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        # Dời các lô có hạn sau key, hoặc cùng hạn nhưng mã lớn hơn key, sang phải
        while j >= 0 and (result[j][2] > key[2] or (result[j][2] == key[2] and result[j][0] > key[0])):
            result[j + 1] = result[j]
            j = j - 1
        result[j + 1] = key
    return result


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if len(lots) == 0:
        raise ValueError("Kho trống")

    # Tìm vị trí lô đứng đầu theo (hạn dùng, mã lô)
    first_index = 0
    for i in range(1, len(lots)):
        if (lots[i][2] < lots[first_index][2]
                or (lots[i][2] == lots[first_index][2] and lots[i][0] < lots[first_index][0])):
            first_index = i
    return lots.pop(first_index)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    rows = sort_by_expiry(lots)
    result = []
    for lot in rows:
        # Chỉ tính hạn dùng trước ngày kiểm tra, đúng ngày thì chưa hết hạn
        if lot[2] < today:
            result.append(lot)
    return result
