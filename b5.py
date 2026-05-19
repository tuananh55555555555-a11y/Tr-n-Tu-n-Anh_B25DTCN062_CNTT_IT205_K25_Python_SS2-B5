patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân bằng số nguyên: "))
spo2_level = float(input("Nhập nồng độ oxy trong máu - SpO2: "))
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))
has_insurance = input("Bạn có thẻ BHYT không: ")

if spo2_level < 90 or heart_rate > 120:
    triage_result = "Báo động ĐỎ (Cấp cứu khẩn)"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_result = "Báo động VÀNG (Theo dõi sát)"

else:
    triage_result = "XANH (Khám thường)"

base_fee = 500000
if patient_age < 6 or patient_age >= 80:
    final_fee = 0
elif has_insurance == "yes":
    final_fee = base_fee * 0.5
else:
    final_fee = base_fee

print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f"Họ và tên bệnh nhân : {patient_name}")
print(f"Tuổi                : {patient_age}")
print(f"SpO2                : {spo2_level}%")
print(f"Nhịp tim            : {heart_rate} nhịp/phút")
print(f"Có BHYT             : {has_insurance}")
print(f"KẾT QUẢ PHÂN LUỒNG : {triage_result}")
print(f"Tạm ứng viện phí   : {final_fee} VNĐ")

print("LOG HỆ THỐNG")
print(f"patient_name  = {patient_name} {type(patient_name)}")
print(f"patient_age   = {patient_age} {type(patient_age)}")
print(f"spo2_level    = {spo2_level} {type(spo2_level)}")
print(f"heart_rate    = {heart_rate} {type(heart_rate)}")
print(f"has_insurance = {has_insurance} {type(has_insurance)}")
print(f"base_fee      = {base_fee} {type(base_fee)}")
print(f"final_fee     = {final_fee} {type(final_fee)}") 