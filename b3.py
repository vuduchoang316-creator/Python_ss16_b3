# # Phân tích Input/Output cho từng hàm: Xác định rõ hàm nào nhận tham số gì, trả về (return) kiểu dữ liệu gì. Đặc biệt chú trọng vào các Helper Functions (validate_gender, find_patient_index).
# # Đề xuất giải pháp: Giải thích cách chuỗi (String) và mảng (List) tương tác với nhau trong bài toán này. Việc truyền patient_list vào các hàm thực chất là truyền tham chiếu (reference) hay truyền giá trị (value)?
# Chức năng 1 xây dựng hàm  display_patients(patients_loist): Khi người dùng lựa chọn 1 hàm thực hiện chức năng in ra list danh sách theo dạng bảng , thực hiện duyệt qua các list danh sách và truyền vào bảng . Lập điều kiện danh sách nếu trống ,  hiển thị thông báo bệnh nhân trống và out chương trình 1 
# Chức năng 2 : Thiết lập hàm thêm bệnh nhân , add_patient(patient_list) trong hàm cho người dùng vào các thông tin cần thiết : Mã BN, Tên BN, Giới tính, Chẩn đoán bệnh, lập hàm validate_gender(gender_input) để validate giới tính nhập vào , các thống tin cần chuyển hóa , dùng strip() để xóa khoảng trắng 3 đầu , dùng upper() để viết hoa toàn bộ với mã bệnh nhân , Tên bệnh nhân: Xóa khoảng trắng dư thừa, viết hoa chữ cái đầu mỗi từ (Title case),Chẩn đoán bệnh: Viết hoa chữ cái đầu tiên của câu (Capitalize), sau khi các trường hợp lỗi được thỏa mãn thêm mới vào trong list , còn check mã bệnh nhân trùng cần duyệt qua list danh sách tìm kiếm nếu tìm thấy trả về true báo lỗi và cho người dùng nhập lại 
# chức năng 3:Yêu cầu nhập mã bệnh nhân cần cập nhật.
# Yêu cầu dùng hàm phụ trợ: Viết hàm find_patient_index(patient_list, patient_id) lặp qua danh sách, so sánh mã BN (nhớ xóa khoảng trắng và viết hoa trước khi so sánh). Trả về chỉ mục (index) của bệnh nhân trong list lớn, nếu không thấy trả về -1.
# Nếu tìm thấy (index khác -1), cho phép người dùng nhập chẩn đoán mới. (Chẩn đoán mới cũng phải được chuẩn hóa chuỗi). Cập nhật lại phần tử thứ 3 (index 3) của list con tương ứng.
# Nếu không thấy, thông báo: "Không tìm thấy hồ sơ mang mã [Mã BN]!".
# * Chức năng 4: Tìm kiếm và thống kê theo tên bệnh:
# Hàm đề xuất: search_by_disease(patient_list)

# Yêu cầu người dùng nhập từ khóa tên bệnh (ví dụ: "viem", "Sot").

# Duyệt qua toàn bộ danh sách. Sử dụng toán tử in và các hàm chuyển đổi chữ thường .lower() để tìm kiếm linh hoạt (không phân biệt hoa/thường).

# In ra màn hình danh sách các bệnh nhân mắc bệnh chứa từ khóa đó.

# Cuối cùng in ra tổng số lượng: "Có tổng cộng {số lượng} bệnh nhân mắc bệnh liên quan đến '{từ khóa}'."

# Tìm kiếm theo từ khóa có kết quả


patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def display_patients(patients):
    print("--- DANH SÁCH BỆNH NHÂN ĐIỀU TRỊ ---")
    if patients == []:
        print("Danh sách hiện đang trống")
        return False
    for i, value in enumerate(patients):
        print(f"{i+1}. Mã: {value[0]:<5} | Tên: {value[1]:<20} | Giới tính: {value[2]:<5} | Bệnh: {value[3]} ")
def validate_gender(gender_input):
    if gender_input == "Nam" or gender_input == "Nu":
        return True
    return False

def check_id_patient (patients,input_id):
    for i,value in enumerate(patients):
        if input_id == value[0]:
            return i
        return -1
    
def add_patient(patients):
    while True:
        patient_id_input = input("Nhập mã bệnh nhân: ").strip().upper()
        if not patient_id_input:
            print("Mã bệnh nhân không hợp lệ (không được để trống)")
            continue
        if check_id_patient(patients,patient_id_input) != -1:
            print("Mã bệnh nhân đã tồn tại vui lòng nhập lại.")
            continue
        break
    while True:
        name_patient = input("Nhập tên bệnh nhân: ").strip().title()
        if not name_patient:
            print("Lỗi tên bệnh nhân không hợp lệ (Không được để trống)")
            continue
        break
    while True:
        gender_input = input("Nhập giớ tính của bệnh nhân: ").strip().title()
        if not gender_input:
            print("Lỗi giới tính không hợp lệ (Không được để trống)")
            continue
        if not validate_gender(gender_input):
            print("Giới tính không hợp lệ vui lòng nhập lại (Giới tính chứa Nữ , Nam)")
            continue
        break
    while True:
        disease_diagnosis = input("Nhập bệnh của bệnh nhân: ").strip().capitalize()
        if not disease_diagnosis:
            print("Lỗi chuẩn đoán bệnh không hợp lệ (Không được để trống)")
            continue
        break
    new_patient = [patient_id_input,name_patient,gender_input,disease_diagnosis]
    patients.append(new_patient)
    print("Thêm bệnh nhân thành công")
    return

def update_diagnosis(patients):
    input_id = input("Nhập mã bệnh nhân: ").strip().upper()
    if not input_id:
        print("Mã bệnh nhân không được để trống")
        return
    index = check_id_patient(patients,input_id)
    if index == -1 :
        print(f"Không tìm thấy hồ sơ có mã {input_id}")
        return
    print(f"Tìm thấy bệnh nhân : {patients[index][1]}")
    print(f"Chuẩn đoán hiện tại : {patients[index][3]}")
    update_diagnosis = input("Nhập chuẩn đoán mới: ")
    patients[index][3] = update_diagnosis
    print("Cập nhật thành công")
def search_by_disease(patients):
    print("--- TÌM KIẾM TÊN BỆNH NHÂN THEO BỆNH ---")
    input_diagnosis = input("Nhập từ khóa tên bệnh: ").strip().capitalize()
    check = False
    for value in patients:
        if value[3].startswith(input_diagnosis):
            check = True
            print(f"Mã: {value[0]:<5} | Tên: {value[1]:<20} | Giới tính: {value[2]:<5} | Bệnh: {value[3]}")
            
    if check == False:
        print("Danh sách trống")
        return

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1.Hiển thị danh sách bệnh nhân
2.Tiếp nhận bệnh nhân mới
3.Cập nhật chẩn đoán bệnh theo mã BN
4.Tìm kiếm và thống kê theo tên bệnh
5.Thoát chương trình
===========================================
""")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice :
        case "1":
            display_patients(patients)
        case "2":
            add_patient(patients)
        case '3':
            update_diagnosis(patients)
        case '4':
            search_by_disease(patients)
        case '5':
            print("Đã thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng chọn lại chức năng.")

