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

    print(f"Giao dịch thành công!")
    print(f"Số dư tài khoản hiện tại: {user_account_balance:,} VND")


def check_withdrawal_rules(amount):
    global atm_vault_balance, user_account_balance

    fee = 1100
    total_amount = amount + fee

    if total_amount > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return ("OK", total_amount)


def execute_withdrawal(total_deduction, amount_to_dispense):
    global atm_vault_balance, user_account_balance

    print("Giao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND")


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
            if 1 <= choice <= 4:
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
                    amount = int(input("Nhập tiền nạp: "))
                    if amount > 0:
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
                    if amount_to_dispense > 0:
                        break
                    else:
                        print("Tiền cần rút phải lớn hơn 0!")
                except ValueError:
                    print("Tiền cần rút phải lớn hơn 0!")

            result = check_withdrawal_rules(amount_to_dispense)

            if result == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Tài khoản không đủ số dư.")

            elif result == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

            else:
                total_deduction = result[1]
                execute_withdrawal(total_deduction, amount_to_dispense)

        case 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break



        