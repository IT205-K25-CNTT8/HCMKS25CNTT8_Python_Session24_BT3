class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            return 0
        earned = bill_amount // 10000
        self.__points += earned
        upgraded = False
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            upgraded = True
        return earned, upgraded

    def redeem_points(self, points_to_use):
        if not isinstance(points_to_use, int) or points_to_use <= 0:
            return False, 0
        if points_to_use > self.__points:
            return False, self.__points
        self.__points -= points_to_use
        discount = points_to_use * MemberCard.point_value_vnd
        return True, discount

    @classmethod
    def update_point_value(cls, new_value):
        if isinstance(new_value, int) and new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False
        if not card_id.startswith("RC"):
            return False
        return card_id[2:].isdigit()


cards_database = []

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")
    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        if not cards_database:
            print("Danh sách trống")
        else:
            for i, c in enumerate(cards_database, 1):
                print(f"{i}. Mã: {c.card_id} | Tên: {c.name} | Điểm: {c.points} | Hạng: {c.tier}")

    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
        card_id = input("Nhập mã thẻ: ")
        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue
        if any(c.card_id == card_id for c in cards_database):
            print("Mã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            continue
        name = input("Nhập tên khách hàng: ")
        card = MemberCard(card_id, name)
        cards_database.append(card)
        print("\nĐăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {card.card_id}")
        print(f"Tên khách hàng: {card.name}")
        print(f"Điểm ban đầu: {card.points}")
        print(f"Hạng thẻ: {card.tier}")

    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
        card_id = input("Nhập mã thẻ: ")
        card = next((c for c in cards_database if c.card_id == card_id), None)
        if not card:
            print("Không tìm thấy thẻ!")
            continue
        try:
            bill = int(input("Nhập tổng tiền hóa đơn: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue
        earned, upgraded = card.earn_points(bill)
        print(f"\nKhách hàng: {card.name}")
        print(f"Hóa đơn: {bill:,} VNĐ")
        print(f"Số điểm được tích: {earned}")
        print(f"Tổng điểm hiện tại: {card.points}")
        if upgraded:
            print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        card_id = input("Nhập mã thẻ: ")
        card = next((c for c in cards_database if c.card_id == card_id), None)
        if not card:
            print("Không tìm thấy thẻ!")
            continue
        try:
            pts = int(input("Nhập số điểm muốn sử dụng: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue
        success, value = card.redeem_points(pts)
        if not success:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {card.points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {card.points}")
        else:
            print(f"\nĐã trừ {pts} điểm.")
            print(f"Khách hàng được giảm giá {value:,} VNĐ vào hóa đơn!")
            print(f"Số điểm còn lại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        try:
            new_val = int(input("Nhập tỷ giá mới cho 1 điểm: "))
        except:
            print("Dữ liệu không hợp lệ!")
            continue
        if MemberCard.update_point_value(new_val):
            print("\nCập nhật tỷ giá thành công!")
            print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        else:
            print("Cập nhật thất bại!")

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")