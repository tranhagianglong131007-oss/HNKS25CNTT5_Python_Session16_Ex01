# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    raw_diagnosis = raw_diagnosis.strip()
    raw_diagnosis = raw_diagnosis.title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(raw_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

# Tại sao hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis? 
# (Gợi ý: giải thích về tính chất của String trong Python).
# vì chưa gán lại giá trị của biến 

# Để các hàm xử lý chuỗi ở trên thực sự phát huy tác dụng và chuỗi mới được lưu lại, ta cần sửa lại cú pháp gán biến như thế nào?
# raw_diagnosis = raw_diagnosis.strip()
# raw_diagnosis = raw_diagnosis.title()

# Phương thức extend() của List hoạt động như thế nào khi tham số truyền vào là một chuỗi văn bản (String)? 
# Phương thức extend() của List khi tham số truyền vào là một chuỗi văn bản (String) sẽ lấy từng ký tự trong chuỗi để thêm vào list

# Tại sao kết quả in ra lại xuất hiện các ký tự 'v', 'i', 'E', 'm' nằm rời rạc?
# vì phương thức extend() của List khi tham số truyền vào là một chuỗi văn bản (String) sẽ lấy từng ký tự trong chuỗi để thêm vào list

# Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi (ví dụ: "Viem Phe Quan") vào danh sách, 
# ta cần thay thế extend() bằng phương thức nào của List?
# chúng ta cần thay thế extend() bằng phương thức append()