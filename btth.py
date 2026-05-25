ten_benh_nhan = input ("Nhap ten benh nhan: ")
gioi_tinh = input ("Nhap gioi tinh: ")
nam_sinh = int (input ("Nhap nam sinh: "))
so_dien_thoai = input ("Nhap so dien thoai: ")
email = input ("Nhap email: ")
trieu_chung_ban_dau = input ("Nhap trieu chung ban dau: ")
chi_phi_kham = float(input ("Nhap chi phi kham: "))

ma_benh_nhan = "BN" + str(nam_sinh) + "001"

print ("\n --- THẺ BỆNH NHÂN ---")
print ("Mã BN: ", ma_benh_nhan)
print ("Tên bệnh nhân: ", ten_benh_nhan)
print ("Giới tính: ", gioi_tinh)
print ("Năm sinh: ", nam_sinh)
print ("Số điện thoại: ", so_dien_thoai)
print ("Email: ", email)
print ("Triệu chứng ban đầu: ", trieu_chung_ban_dau)
print ("Chi phí khám: ", chi_phi_kham)