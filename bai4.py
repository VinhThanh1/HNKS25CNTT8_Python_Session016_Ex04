patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


def find_patient_index(records, patient_id):
    patient_id = patient_id.strip().upper()

    for index in range(len(records)):
        if records[index].startswith(patient_id + "-"):
            return index

    return -1


def display_records(records):
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return

    print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")

    for index in range(len(records)):
        info = records[index].split("-")

        print(
            str(index + 1) + ". [" + info[0] + "] "
            + info[1]
            + " | Năm sinh: " + info[2]
            + " | Chẩn đoán: " + info[3]
        )

    print("--------------------------------------------------------------------------")


def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return

    patient_name = input("Nhập tên bệnh nhân: ")
    patient_name = patient_name.strip().replace("-", " ").title()

    current_year = 2026

    while True:
        birth_year = input("Nhập năm sinh: ").strip()

        if (
            birth_year.isdigit()
            and 1900 <= int(birth_year) <= current_year
        ):
            break

        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")

    diagnosis = input("Nhập chẩn đoán: ")
    diagnosis = diagnosis.strip().replace("-", " ").capitalize()

    record = "-".join([
        patient_id,
        patient_name,
        birth_year,
        diagnosis
    ])

    records.append(record)

    print("\nThêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    patient_id = patient_id.strip().upper()

    index = find_patient_index(records, patient_id)

    if index == -1:
        print("\nKhông tìm thấy bệnh nhân mang mã " + patient_id + "!")
        return

    info = records[index].split("-")

    print("\nTìm thấy bệnh nhân:", info[1])
    print("Chẩn đoán hiện tại:", info[3])

    new_diagnosis = input("Nhập chẩn đoán mới: ")
    new_diagnosis = new_diagnosis.strip().replace("-", " ").capitalize()

    info[3] = new_diagnosis

    records[index] = "-".join(info)

    print("\nCập nhật chẩn đoán thành công!")


def generate_age_report(records):
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    current_year = 2026

    children = 0
    adults = 0
    elderly = 0

    for record in records:
        info = record.split("-")

        age = current_year - int(info[2])

        if age < 16:
            children += 1
        elif age <= 60:
            adults += 1
        else:
            elderly += 1

    print("Trẻ em:", children, "bệnh nhân")
    print("Trưởng thành:", adults, "bệnh nhân")
    print("Người cao tuổi:", elderly, "bệnh nhân")
    print("--------------------------------------")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")

    choice = input("Chọn chức năng (1-5): ").strip()

    if choice == "1":
        display_records(patient_records)

    elif choice == "2":
        add_patient(patient_records)

    elif choice == "3":
        update_diagnosis(patient_records)

    elif choice == "4":
        generate_age_report(patient_records)

    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5!")