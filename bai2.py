# câu 2

total_error = 0

while True:
    defective_goods = int(input("Nhập số hàng lỗi ở mỗi quầy:"))
    if defective_goods == -1:
        print("Đã thống kê xong.")
        break
    else :
        total_error+=defective_goods

    
print("Tổng số hàng lỗi thu hồi trong ngày là:",total_error)
