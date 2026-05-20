

print("===== HỆ THỐNG ONBOARDING NHÂN SỰ TECHCORP =====")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):

    print(f"\n===== NHẬP THÔNG TIN NHÂN VIÊN THỨ {employee_number} =====")

    # Nhập dữ liệu từ HR
    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên nhân viên: ")
    department = input("Nhập phòng ban công tác: ")

    # KIỂM TRA EDGE CASES
    # - Bỏ trống dữ liệu
    # - Chỉ nhập khoảng trắng
    if employee_id.strip() == "" or full_name.strip() == "":

        print("\nLỖI DỮ LIỆU!")
        print("Mã nhân viên và Họ tên không được để trống.")
        print("Hồ sơ không được tạo.")

        # Bỏ qua việc in phiếu
        continue

    # IN PHIẾU HỒ SƠ ĐIỆN TỬ
    print("\n========== PHIẾU HỒ SƠ NHÂN SỰ ==========")

    print(f"Mã nhân viên : {employee_id}")
    print(f"Họ và tên    : {full_name}")
    print(f"Phòng ban    : {department}")

    print("Trạng thái   : Hồ sơ hợp lệ")
    print("==========================================")

print("\n Đã hoàn tất onboarding cho 3 nhân sự!")
print("Hệ thống kết thúc.")