import json
import csv
import os

data = {
    "subjects": []
}

def load_data(filename):
    if filename.endswith('.json') and os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    elif filename.endswith('.csv') and os.path.exists(filename):
        subjects = []
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                subjects.append(row)
        return {"subjects": subjects}
    return {"subjects": []}

def save_data(filename, data):
    if filename.endswith('.json'):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    elif filename.endswith('.csv'):
        if data["subjects"]:
            keys = data["subjects"][0].keys()
            with open(filename, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data["subjects"])

def add_subject():
    name = input("Tên môn học: ")
    semester = input("Kỳ học: ")
    credit = int(input("Số tín chỉ: "))
    score = float(input("Điểm số: "))
    data["subjects"].append({
        "name": name,
        "semester": semester,
        "credit": credit,
        "score": score
    })
    print("Đã thêm môn học.")

def edit_subject():
    view_subjects()
    idx = int(input("Nhập số thứ tự môn học cần sửa: ")) - 1
    if 0 <= idx < len(data["subjects"]):
        print("Nhấn Enter để giữ nguyên giá trị cũ.")
        subj = data["subjects"][idx]
        name = input(f"Tên môn học ({subj['name']}): ") or subj['name']
        semester = input(f"Kỳ học ({subj['semester']}): ") or subj['semester']
        credit = input(f"Số tín chỉ ({subj['credit']}): ") or subj['credit']
        score = input(f"Điểm số ({subj['score']}): ") or subj['score']
        subj.update({
            "name": name,
            "semester": semester,
            "credit": int(credit),
            "score": float(score)
        })
        print("Đã cập nhật môn học.")
    else:
        print("Số thứ tự không hợp lệ.")

def delete_subject():
    view_subjects()
    idx = int(input("Nhập số thứ tự môn học cần xóa: ")) - 1
    if 0 <= idx < len(data["subjects"]):
        del data["subjects"][idx]
        print("Đã xóa môn học.")
    else:
        print("Số thứ tự không hợp lệ.")

def view_subjects():
    print("\nBảng điểm:")
    print("STT | Tên môn | Kỳ | Tín chỉ | Điểm số")
    for i, subj in enumerate(data["subjects"], 1):
        print(f"{i:3} | {subj['name']:15} | {subj['semester']:5} | {subj['credit']:8} | {subj['score']:7}")

def calculate_gpa(semester=None):
    subjects = data["subjects"]
    if semester:
        subjects = [s for s in subjects if s["semester"] == semester]
    total_credits = sum(s["credit"] for s in subjects)
    if total_credits == 0:
        return 0.0
    gpa = sum(s["score"] * s["credit"] for s in subjects) / total_credits
    return round(gpa, 2)

def main():
    filename = input("Nhập tên file dữ liệu (.json hoặc .csv): ")
    global data
    data = load_data(filename)
    while True:
        print("\n--- Quản lý điểm sinh viên ---")
        print("1. Thêm môn học")
        print("2. Sửa môn học")
        print("3. Xóa môn học")
        print("4. Xem bảng điểm")
        print("5. Tính GPA theo kỳ")
        print("6. Tính GPA tổng")
        print("7. Lưu dữ liệu")
        print("8. Thoát")
        choice = input("Chọn chức năng: ")
        if choice == '1':
            add_subject()
        elif choice == '2':
            edit_subject()
        elif choice == '3':
            delete_subject()
        elif choice == '4':
            view_subjects()
        elif choice == '5':
            semester = input("Nhập kỳ cần tính GPA: ")
            gpa = calculate_gpa(semester)
            print(f"GPA kỳ {semester}: {gpa}")
        elif choice == '6':
            gpa = calculate_gpa()
            print(f"GPA tổng: {gpa}")
        elif choice == '7':
            save_data(filename, data)
            print("Đã lưu dữ liệu.")
        elif choice == '8':
            break
        else:
            print("Chức năng không hợp lệ.")

if __name__ == "__main__":
    main()
