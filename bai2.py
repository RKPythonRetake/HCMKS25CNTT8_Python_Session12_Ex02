saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("=========================================================")
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("=========================================================")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    print("=========================================================")

    choice = input("Mời bạn chọn chức năng: ").strip()

    if choice == "1":
        print("Danh sách sổ tiết kiệm:")
        if saving_accounts:
            for idx, item in enumerate(saving_accounts):
                print(f"{idx + 1}. Mã sổ: {item['account_id']} | Khách hàng: {item['customer_name']} | Số tiền gửi: {item['balance']} | Kỳ hạn: {item['term_months']} tháng | Lãi suất: {item['interest_rate']}%/năm | Trạng thái: {item['status']}")
        else:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        print()
    
    elif choice == "2":
        new_saving_acc = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        
        is_duplicate = False
        for acc in saving_accounts:
            if acc["account_id"] == new_saving_acc:
                is_duplicate = True
                break
        if is_duplicate:
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue

        customer_name = input("Nhập tên khách hàng: ").strip()
        if not customer_name:
            print("Tên khách hàng không được để trống")
            continue

        try:
            balance = int(input("Nhập số tiền gửi: "))
            months = int(input("Nhập kỳ hạn gửi theo tháng: "))
            if balance <= 0 or months <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ\n")
                continue
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ\n")
            continue

        try:
            interest_rate = float(input("Nhập lãi suất năm: "))
            if interest_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        saving_accounts.append({
            "account_id": new_saving_acc,
            "customer_name": customer_name,
            "balance": balance,
            "term_months": months,
            "interest_rate": interest_rate,
            "status": "active"
        })
        print("Mở sổ tiết kiệm thành công!\n")

    elif choice == "3":
        target_acc = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
        
        account_found = None
        for i in saving_accounts:
            if i['account_id'] == target_acc:
                account_found = i
                break
        
        if not account_found:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue
            
        if account_found['status'] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue

        new_name = input("Nhập tên khách hàng mới: ").strip()
        if not new_name:
            print("Tên khách hàng không được để trống")
            continue

        try:
            new_balance = int(input("Nhập số tiền gửi mới: "))
            new_months = int(input("Nhập kỳ hạn mới theo tháng: "))
            if new_balance <= 0 or new_months <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
        except ValueError:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ\n")
            continue

        try:
            new_rate = float(input("Nhập lãi suất năm mới: "))
            if new_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
        except ValueError:
            print("Lãi suất không hợp lệ!")
            continue

        account_found['customer_name'] = new_name
        account_found['balance'] = new_balance
        account_found['term_months'] = new_months
        account_found['interest_rate'] = new_rate
        print("Cập nhật thông tin sổ tiết kiệm thành công!")

    elif choice == "4":
        target_acc = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
        
        account_found = None
        for i in saving_accounts:
            if i['account_id'] == target_acc:
                account_found = i
                break
                
        if not account_found:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if account_found['status'] == "closed":
            print("Sổ tiết kiệm này vốn đã được tất toán từ trước.")
            continue

        account_found['status'] = "closed"
        print("Đã hoàn thành tất toán")

    elif choice == "5":
        target_acc = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        
        account_found = None
        for i in saving_accounts:
            if i['account_id'] == target_acc:
                account_found = i
                break

        if not account_found:
            print("Không tìm thấy mã sổ tiết kiệm")
            continue

        if account_found['status'] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán")
            continue

        profit = account_found['balance'] * account_found['interest_rate'] / 100 * account_found['term_months'] / 12
        print(f"Tiền lãi dự kiến = {profit:,}đ")
        print(f"Tổng tiền nhận khi đến hạn = {account_found['balance'] + profit:,}đ\n")

    elif choice == "6":
        target_acc = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        
        account_found = None
        for i in saving_accounts:
            if i['account_id'] == target_acc:
                account_found = i
                break

        if not account_found:
            print("Không tìm thấy mã sổ tiết kiệm\n")
            continue

        if account_found['status'] == "closed":
            print("Không thể thao tác với sổ tiết kiệm đã tất toán\n")
            continue

        try:
            actual_months = int(input("Nhập số tháng thực gửi: "))
            if actual_months <= 0:
                print("Số tháng thực gửi không hợp lệ!\n")
                continue
        except ValueError:
            print("Số tháng thực gửi không hợp lệ!\n")
            continue

        if actual_months < account_found['term_months']:
            print("-> Trạng thái: Rút trước hạn")
            applied_rate = 0.5
        else:
            print("-> Trạng thái: Rút đúng hạn / Đủ điều kiện hưởng lãi ban đầu")
            applied_rate = account_found['interest_rate']

        actual_profit = account_found['balance'] * applied_rate / 100 * actual_months / 12
        total_received = account_found['balance'] + actual_profit

        print(f"Lãi suất áp dụng: {applied_rate}%/năm")
        print(f"Tiền lãi thực nhận = {actual_profit:,}đ")
        print(f"Tổng tiền thực nhận = {total_received:,}đ\n")

    elif choice == "7":
        print("Đang thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại\n")