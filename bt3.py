students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def display_students():
    print("danh sach hoc sinh: ")
    for item in students:
        print(f'id: {item["student_id"]}, name: {item["name"]}, score: {item["math_score"]}, {item["english_score"]}')

def add_student():
        new_id = input("nhap vao id hoc sinh moi: ")
        found= find_student_by_id(new_id)

        if found ==False:
            print("id đã tồn tại !!")
            return 

        new_name = input("nhap vao name moi: ").strip()
        if new_name=="":
            print("chưa nhập tên!")
            return

        new_score= float(input("nhap vao diem mon toan: "))
        new_score_e= float(input("nhap vao diem mon tieng anh: "))

        if new_score < 0 or new_score >10:
            print("nhap sai diem !")
            return

        new_students = {
             "student_id": new_id,
        "name": new_name,
        "math_score": new_score,
        "english_score": new_score_e
        }

        students.append(new_students)

def find_student_by_id(new_id):
    for item in students:
        if item["student_id"] == new_id:
            return False
    return True

def update_score(id_to_update):
    new_math_score= float(input("nhap vao diem mon toan: "))
    new_score_e= float(input("nhap vao diem mon tieng anh: "))
    for item in students:
        if item["student_id"] ==id_to_update:
            item["math_score"] = new_math_score
            item["english_score"] = new_score_e
            return 
        
def evaluate_students():
    for item in students:
        tb= (item["math_score"]+ item["english_score"] ) / 2
        rank=get_rank(tb)
        print(f'id: {item["student_id"]}, name: {item["name"]}, trunh bình: {tb}, rank: {rank}')

    
def get_rank(tb):
    if tb>= 8 and tb <=10:
        return "giỏi"
    elif tb <8 and tb >=6.5:
        return "khá"
    elif tb>=5 and tb<6.5:
        return "trung bình"
    else:
        return "yếu"

while True:

    print("=" * 55)
    print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("=" * 55)
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("=" * 55)
    choice = input("nhap vao lua chon cua ban: ")
    if choice not in ["1", "2", "3", "4", "5"]:
        print("nhap sai lua chon")
        continue

    if choice =="1":
      display_students()

    elif choice =="2":
        add_student()


    elif choice == "3":
        id_to_update= input("nhap vao id de cap  nhat diem: ")
        found=find_student_by_id(id_to_update)
        if found == False:
            update_score(id_to_update)
        else:
            print("id không tồn tại: ")
            continue

    elif choice =="4":
        evaluate_students()



    elif choice == "5":
        print("mái bái")
        break

