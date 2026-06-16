from tabulate import tabulate 
class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0
    @property 
    def balance(self):
        return self.__balance
    @property
    def account_name(self):
        return self.__account_name
    @account_name.setter
    def account_name(self, value):
        value = value.strip()
        if value == "":
            raise ValueError("Tên tài khoản không được để trống")
        self.__account_name = value.upper()
    @staticmethod
    def validate_account_number(account_number):
        if len(account_number) == 10 and account_number.isdigit():
            return True
        return False
    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee
    
    def deposit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            return False
        total_price = amount + BankAccount.transaction_fee
        if total_price > self.balance:
            return False
        else:
            self.__balance -= total_price
            return True
    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Tên ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee} VND ")
current_account = None

def add_bank_account():
    print("--- MỞ TÀI KHOẢN MỚI ---")
    new_stk = input("Nhập số tài khoản 10 chữ số: ")
    if not BankAccount.validate_account_number(new_stk):
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")
        return
    new_name = input("Nhập tên chủ tài khoản: ")
    try:
        list_emp = BankAccount(new_stk, new_name)
    except ValueError as e:
        print(e)
        return
    print(f"""
    Mở tài khoản thành công!
    Số tài khoản: {new_stk}
    Tên chủ tài khoản: {list_emp.account_name}
    """)
    return list_emp
def render_list():
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
    else:
        current_account.display_info()
def update_price():
    global current_account
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return
    while True:
        print("""
        --- GIAO DỊCH NẠP / RÚT TIỀN ---
        1. Nạp tiền
        2. Rút tiền
        """)
        choice = input("Chọn loại giao dịch (1-2): ")
        match choice:
            case "1":
                try:
                    price = int(input("Nhập số tiền giao dịch: "))
                except ValueError:
                    print("Vui lòng nhập số hợp lệ")
                    return
                if current_account.deposit(price) == False:
                    print("Số tiền giao dịch phải lớn hơn 0")
                    return
                print(f"Nạp tiền thành công: +{price:,} VND")
                print(f"Số dư mới: {current_account.balance:,} VND")
                break
            case "2":
                try:
                    price = int(input("Nhập số tiền giao dịch: "))
                except ValueError:
                    print("Vui lòng nhập số hợp lệ")
                    return
                if current_account.withdraw(price) == False:
                    print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
                    return
                print(f"Rút tiền thành công: -{price:,} VND")
                print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
                print(f"Số dư mới: {current_account.balance:,} VND")
                break
            case _:
                print("Mời bạn nhập lại, không tồn tại chức năng này")
def update_name():
    global current_account
    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return
    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ").strip()
    current_account.account_name = new_name
    if new_name != "":
        print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")
def update_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí hiện tại:{BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
    except ValueError:
        print("Phí giao dịch không hợp lệ")
        return
    if new_fee < 0:
        print("Phí giao dịch không được âm")
        return
    BankAccount.update_transaction_fee(new_fee)
    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành: {new_fee:,} VND")
def main():
    global current_account
    while True:
        print("""
        ===== VIETCOMBANK DIGIBANK SIMULATOR =====
        1. Mở tài khoản mới
        2. Xem thông tin tài khoản
        3. Giao dịch Nạp / Rút tiền
        4. Cập nhật Tên chủ tài khoản
        5. Đổi phí giao dịch hệ thống
        6. Thoát chương trình
        ==========================================
        """)
        choice = input("Mời bạn nhập chức năng: ")
        match choice:
            case "1":
                current_account = add_bank_account()
            case "2":
                render_list()
            case "3":
                update_price()
            case "4":
                update_name()
            case "5":
                update_fee()
            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
            case _:
                print("Không có chức năng hiện tại")
                return
main()