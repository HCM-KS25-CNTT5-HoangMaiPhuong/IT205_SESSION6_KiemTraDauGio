# câu 1

quantity = int(input("Nhập số lượng tồn kho:"))

if quantity >= 50 :
    print("Tình trạng: Hàng đầy kho")
elif quantity < 50 and quantity >=10:
    print("Tình trạng: Mức an toàn")
elif quantity < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")



