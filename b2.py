# Mã nguồn hiện tại

print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = input ("Nhập cân nặng bệnh nhân : ")

print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)

# Trưởng nhóm IT viết thêm dòng này dể kiểm tra dữ Liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(weight))

# Nguyên nhân gây lỗi
# Khi nhập dữ liệu bằng input() mà ko gán kiểu dữ liệu cho nó thì dữ liệu nhập vào sẽ là kiểu string
# Nên khi nhập vào cân nặng bằng input() mà ko gán cho nó kiểu dữ liệu int hay float thì cân nặng đấy sẽ là string,gây lỗi khi thực hiện các tính toán

# Sửa mã nguồn

print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TON --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = float(input ("Nhập cân nặng bệnh nhân : "))

print (" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : " , name_patient)
print ("Cân nặng dã nhập : ", weight)
