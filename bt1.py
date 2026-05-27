total = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total >= 500000:
    giam_gia = int(total * 0.1)
    phai_tra = total - giam_gia
else: 
    giam_gia = 0
    phai_tra = total

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", giam_gia, "VND")
print("Tổng tiền khách phải trả:", phai_tra, "VND")