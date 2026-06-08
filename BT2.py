# Phân tích và giải pháp 
# Cập nhật trực tiếp trạng thái tài chính của toàn bộ hệ thống (như thay đổi lượng tiền trong khay chứa ATM hoặc số dư tài khoản sau khi nạp rút tiền thành công)
# Các hàm này cần từ khóa global ở dòng đầu tiên : deposit_money () , execute_withdrawl()
# Khi hàm thực hiện nhiệm vị kiểm tra , tính toán thuần túy mà không làm thay đổi dữ liệu gốc . Việc truyền tham số giúp hoạt động độc lập , an toàn và dễ tái sử dụng 
# Hàm check_withdrawal_rules(amount) nhận vào số tiền muốn rút như một bản sao cục bộ , tính toán biến fee và tổng tiền bị trừ, sau đó chỉ trả về kết quả đánh giá (return ), không trực tiếp đổi ví tiền của người dùng 

# ==========================================
# BIẾN TOÀN CỤC (GLOBAL VARIABLES)
# ==========================================
atm_vault_balance = 50000000  # 50 triệu VND trong khay ATM
user_account_balance = 10000000  # 10 triệu VND trong tài khoản người dùng


# ==========================================
# CÁC HÀM NGHIỆP VỤ (FUNCTIONS)
# ==========================================

def display_balances() -> None:
    """Hiển thị số dư tài khoản của người dùng và số dư tiền mặt của ATM.

    Hàm này phục vụ cả mục đích thông báo cho khách hàng và mục đích debug bài tập.
    """
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,.0f} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,.0f} VND")


def deposit_money(amount: int) -> bool:
    """Nạp tiền vật lý vào máy ATM và cộng vào tài khoản người dùng.

    Args:
        amount (int): Số tiền khách hàng muốn nạp (phải > 0).

    Returns:
        bool: True nếu nạp tiền thành công.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True


def check_withdrawal_rules(amount: int):
    """Kiểm tra các quy tắc và điều kiện rút tiền của hệ thống.

    Args:
        amount (int): Số tiền khách hàng yêu cầu rút.

    Returns:
        tuple: (status_code, total_deduction)
               - status_code: "OK", "INSUFFICIENT_FUNDS", "ATM_OUT_OF_CASH"
               - total_deduction: Tổng số tiền bị trừ sau khi cộng phí giao dịch.
    """
    fee = 1100  # Biến cục bộ: Phí cố định
    total_deduction = amount + fee

    # Kiểm tra điều kiện 1: Máy ATM có đủ tiền mặt vật lý không
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", total_deduction

    # Kiểm tra điều kiện 2: Tài khoản người dùng có đủ tiền chi trả cả gốc lẫn phí không
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", total_deduction

    # Thỏa mãn tất cả điều kiện
    return "OK", total_deduction


def execute_withdrawal(total_deduction: int, amount_to_dispense: int) -> None:
    """Thực hiện trừ tiền vật lý trong ATM và số dư tài khoản của người dùng.

    Args:
        total_deduction (int): Tổng số tiền bị trừ khỏi tài khoản (gồm cả phí).
        amount_to_dispense (int): Số tiền mặt máy thực tế nhả ra cho khách.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense




def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                
                # Bẫy số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                    continue

                if deposit_money(amount):
                    print("Giao dịch thành công!")
                    print(f"Số dư tài khoản hiện tại: {user_account_balance:,.0f} VND.")

            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền là một số nguyên hợp lệ.")

        elif choice == "3":
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))

                # Bẫy số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                    continue

                # Bẫy bội số của 50,000 VND
                if amount % 50000 != 0:
                    print("Số tiền rút phải là bội số của 50,000.")
                    continue

                # Gọi hàm kiểm tra luật rút tiền
                status, total_deduction = check_withdrawal_rules(amount)

                if status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ để thực hiện giao dịch.")
                elif status == "OK":
                    print("Giao dịch đang xử lý...")
                    
                    # Tiến hành cập nhật số dư hệ thống
                    execute_withdrawal(total_deduction, amount)
                    
                    # In hóa đơn / biên lai cho khách hàng
                    print(f"Phí giao dịch: 1,100 VND")
                    print(f"Bạn đã rút thành công {amount:,.0f} VND.")
                    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")

            except ValueError:
                print("Lỗi: Vui lòng nhập số tiền là một số nguyên hợp lệ.")

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()