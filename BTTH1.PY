total_money = int(input("Nhập tổng số tiền hóa đơn ban đầu: "))
if total_money >= 500000:
    sale = total_money * 0.1
else: 
    sale = 0

actually_paid = total_money - sale 
print("--- Hóa Đơn Thanh Toán Rikkei Store ---")
print("Số tiền được giảm giá :", int(sale),"VND")
print("Tổng tiền khách phải trả: ", int(actually_paid),"VND")