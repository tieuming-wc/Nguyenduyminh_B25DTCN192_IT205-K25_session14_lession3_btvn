students = [
    {"id": "RA001", "name": "Nguyễn Văn A", "math": 8.5, "eng": 7.0},
    {"id": "RA002", "name": "Trần Thị B", "math": 9.0, "eng": 9.5}
]
def get_score(prompt):
    while True:
        try:
            val = float(input(prompt))
            if 0 <= val <= 10: return val
            print("Điểm từ 0-10.")
        except: print("Nhập số.")
def display():
    if not students: print("Trống.")
    for s in students:
        print(f"ID: {s['id']} | Tên: {s['name']} | Toán: {s['math']} | Anh: {s['eng']}")
def add():
    sid = input("ID: ").strip().upper()
    if any(s['id'] == sid for s in students): return print("Trùng ID.")
    name = input("Tên: ").title()
    if not name.strip(): return print("Tên rỗng.")
    students.append({"id": sid, "name": name, "math": get_score("Toán: "), "eng": get_score("Anh: ")})
    print("Xong.")
def update():
    sid = input("ID cần sửa: ").strip().upper()
    for s in students:
        if s['id'] == sid:
            s['math'] = get_score("Toán mới: ")
            s['eng'] = get_score("Anh mới: ")
            return print("Đã sửa.")
    print("Không thấy.")
def evaluate():
    for s in students:
        avg = (s['math'] + s['eng']) / 2
        r = "Giỏi" if avg >= 8 else "Khá" if avg >= 6.5 else "Trung bình" if avg >= 5 else "Yếu"
        print(f"ID: {s['id']} | ĐTB: {avg:.2f} | Xếp loại: {r}")
while True:
    print("\n1. Xem | 2. Thêm | 3. Sửa | 4. Xếp loại | 5. Thoát")
    choice = input("Chọn: ")
    match choice:
        case '1': display()
        case '2': add()
        case '3': update()
        case '4': evaluate()
        case '5': break