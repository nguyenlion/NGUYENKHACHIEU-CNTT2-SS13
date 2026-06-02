parking_list = []
auto_id = 1

while True:
    choice = input(f"""
HỆ THỐNG QUẢN LÝ BÃI XE SMART PARKING
1. Check-in (Nhận xe)
2. Báo cáo tồn kho
3. Tìm kiếm xe
4. Check-out (Trả xe và tính phí)
5. Thoát chương trình
Mời bạn chọn chức năng (1-5): """).strip()
    
    if choice == "":
        print("Lựa chọn không được để trống!")
        continue
    if not choice.isdigit():
        print("Lựa chọn phải là số nguyên!")
        continue
        
    choice = int(choice)
    if choice not in [1, 2, 3, 4, 5]:
        print("Chỉ được chọn từ 1 đến 5!")
        continue

    if choice == 1:
        plate = input("Nhập biển số xe: ").strip().upper()
        if plate == "":
            print("Biển số không được để trống!")
            continue
            
        is_exist = next((car for car in parking_list if car["plate"] == plate), None)
        if is_exist:
            print(f"Lỗi logic: Biển số '{plate}' đang nằm trong bãi. Không thể check-in!")
            continue
            
        while True:
            v_type = input("Nhập loại xe (1: Xe máy | 2: Ô tô): ").strip()
            if v_type in ["1", "2"]:
                v_type = int(v_type)
                break
            print("Loại xe chỉ được nhập 1 hoặc 2!")
            
        while True:
            raw_entry = input("Nhập giờ vào (vd: 8.5 cho 8h30): ").strip()
            if raw_entry == "":
                print("Giờ vào không được để trống!")
                continue
            try:
                entry_time = float(raw_entry)
                if entry_time < 0 or entry_time >= 24:
                    print("Lỗi logic: Giờ vào phải từ 0 đến 23.99!")
                    continue
                break
            except ValueError:
                print("Lỗi kiểu dữ liệu: Vui lòng nhập số cho Giờ vào!")

        parking_list.append({
            "id": auto_id,
            "plate": plate,
            "type": v_type,
            "entry_time": entry_time
        })
        print(f"Đã Check-in thành công! ID cấp tự động: {auto_id}")
        auto_id += 1 

    elif choice == 2:
        if len(parking_list) == 0:
            print("Bãi xe hiện tại đang trống!")
        else:
            print(f"{'ID':<5} | {'Biển số':<15} | {'Loại xe':<10} | {'Giờ vào'}")
            for car in parking_list:
                type_name = "Xe máy" if car["type"] == 1 else "Ô tô"
                print(f"{car['id']:<5} | {car['plate']:<15} | {type_name:<10} | {car['entry_time']}")

    elif choice == 3:
        search_plate = input("Nhập biển số cần tìm: ").strip().upper()
        if search_plate == "":
            print("Biển số không được để trống!")
            continue
            
        car = next((c for c in parking_list if c["plate"] == search_plate), None)
        
        if car:
            type_name = "Xe máy" if car["type"] == 1 else "Ô tô"
            print(f"""Đã tìm thấy xe:
  - ID: {car['id']}
  - Biển số: {car['plate']}
  - Loại xe: {type_name}
  - Giờ vào: {car['entry_time']}""")
        else:
            print(f"[ERR-04] Không tìm thấy xe có biển số {search_plate} trong bãi!")

    elif choice == 4:
        out_plate = input("Nhập biển số xe cần lấy: ").strip().upper()
        if out_plate == "":
            print("Biển số không được để trống!")
            continue
            
        car = next((c for c in parking_list if c["plate"] == out_plate), None)
        
        if not car:
            print(f"[ERR-04] Không tìm thấy xe có biển số {out_plate} trong bãi!")
        else:
            while True:
                raw_exit = input(f"Nhập giờ ra cho xe {out_plate}: ").strip()
                if raw_exit == "":
                    print("Giờ ra không được để trống!")
                    continue
                try:
                    exit_time = float(raw_exit)
                    if exit_time < car["entry_time"]:
                        print(f"Lỗi logic: Giờ ra ({exit_time}) không được nhỏ hơn giờ vào ({car['entry_time']})!")
                        continue
                    if exit_time >= 24:
                        print("Lỗi logic: Giờ ra không hợp lệ (phải < 24)!")
                        continue
                    break 
                except ValueError:
                    print("Lỗi kiểu dữ liệu: Vui lòng nhập số hợp lệ!")
                    
            # Định nghĩa giá gửi xe 1 tiếng: Xe máy 5000đ, Ô tô 15000đ
            rate = 5000 if car["type"] == 1 else 15000
            hours_parked = exit_time - car["entry_time"]
            
            if hours_parked == 0:
                hours_parked = 1
                
            total_fee = hours_parked * rate
            parking_list.remove(car)
            
            print(f"""CHECK-OUT THÀNH CÔNG!
  - Biển số: {car['plate']}
  - Thời gian gửi: {hours_parked:.1f} giờ
  - Tổng tiền thanh toán: {total_fee:,.0f} VNĐ""")

    elif choice == 5:
        print("Đang đóng hệ thống Smart Parking... Tạm biệt!")
        break
    