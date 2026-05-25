import random

ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi = float(input("Nhập chi phí khám: "))

ma_bn = "BN" + str(nam_sinh) + str(random.randint(100, 999))

print("\n--- THẺ BỆNH NHÂN ---")
print("Mã BN        :", ma_bn)

print("Tên          :", ten, "(str)")
print("Giới tính    :", gioi_tinh, "(str)")
print("Năm sinh     :", nam_sinh, "(int)")
print("Điện thoại   :", so_dien_thoai, "(str)")
print("Email        :", email, "(str)")
print("Triệu chứng  :", trieu_chung, "(str)")
print("Chi phí      :", chi_phi, "VND (float)")