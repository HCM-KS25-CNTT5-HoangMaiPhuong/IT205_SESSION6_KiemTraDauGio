# Câu 3
ton_kho = 100
while True : 
    export_goods = int(input("Nhập số lượng muốn xuất:"))

    if export_goods < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue

    elif export_goods > ton_kho :
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    
    else :
        remaining_goods =ton_kho-export_goods
        print("Xuất kho thành công!")
        print("Tồn kho còn lại:",remaining_goods)
        break