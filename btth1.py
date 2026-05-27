total_amount = int(input("Nhập tổng tiền hóa đơn bàn đầu: "))
if total_amount >= 500000:
    reduced_amount = int(total_amount * 0.1)
elif total_amount  < 500000:
    reduced_amount = 0

total_amount_payable = total_amount - reduced_amount
print("HÓA ĐƠN THANH TOÁN RIKKEI STORE")
print(f"Số tiền được giảm giá: {reduced_amount} VND")
print(f"Tổng tiền khách phải trả: {total_amount_payable}")
