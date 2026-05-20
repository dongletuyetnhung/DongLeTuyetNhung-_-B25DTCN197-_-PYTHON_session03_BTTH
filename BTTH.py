while True :
    
    quantity = int(input("nhập số lượng nhân viên: "))


    for employer in range(quantity) :
        print(f"nhân viên: {employer + 1}")
        name = input("nhập thông tin nhân viên (họ và tên): ")
        day_work = int(input("số ngày đi làm: "))
        if day_work < 20 :
            status = "cần cải thiện chuyên cần"
        else:
            status = "nhân viên chuyên cần tốt"

        print(f"tên: {name}\nsố ngày đi làm: {day_work}\n{status}")
    
    choice = input("tiếp tục chương trình(y/n): ")
    
    if choice == "n":
        print("chương trình kết thúc")
        break
    