atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances(atm, user):
    print(f"""
--- SỐ DƯ TÀI KHOẢN ---
Tài khoản của bạn: {user:,} VND
(Debug) Tiền mặt trong ATM: {atm:,} VND
""")


def deposit_money(amount):
    global atm_vault_balance, user_account_balance
    atm_vault_balance += amount
    user_account_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")


def check_withdrawal_rules(amount):
    global atm_vault_balance, user_account_balance
    local_fee = 1100
    total_amount = amount + local_fee
    if total_amount > atm_vault_balance:
        return "INSUFFICIENT_FUNDS"
    elif total_amount > user_account_balance:
        return "ATM_OUT_OF_CASH"
    else:
        return "OK", total_amount

def execute_withdrawal(total_deduction, amount_to_dispense):
    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VNĐ")
    global user_account_balance
    user_account_balance -= total_deduction
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


while True:
    print("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
""")
    while True:
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))
            if choice >= 1 and choice <= 4:
                break
            else:
                print("Chọn từ 1 - 4")
        except ValueError:
            print("Chọn từ 1 - 4")
    match choice:
        case 1:
            display_balances(atm_vault_balance, user_account_balance)
        case 2:
            print("--- NẠP TIỀN ---")
            while True:
                try:
                    amount = int(input("Nhập Tiền nạp: "))
                    if amount > 0 :
                        break
                    else:
                        print("Tiền nạp phải lớn hơn 0!")
                except ValueError:
                    print("Tiền nạp phải lớn hơn 0!")
            deposit_money(amount)
        case 3:
            print("--- RÚT TIỀN ---")
            while True:
                try:
                    amount_to_dispense = int(input("Nhập số tiền cần rút: "))
                    if amount_to_dispense > 0 :
                        break
                    else:
                        print("Tiền cần rút phải lớn hơn 0!")
                except ValueError:
                    print("Tiền cần rút phải lớn hơn 0!")
            if check_withdrawal_rules(amount_to_dispense) == "INSUFFICIENT_FUNDS":
                print("Không đủ kinh phí để thực hiện giao dịch!")
            elif check_withdrawal_rules(amount_to_dispense) == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            else:
                total_deduction = check_withdrawal_rules(amount_to_dispense)[1]
                execute_withdrawal(total_deduction, amount_to_dispense)
        case 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break