""" 
Phân tích : 
B1: Nhập số lượng phiếu đăng ký
B2: Kiểm tra số lượng:
- Nếu <= 0 thì báo lỗi và kết thúc.
B3: Dùng vòng lặp để nhập từng phiếu đăng ký.
B4: Tách dữ liệu bằng split("|").
B5: Kiểm tra số phần dữ liệu:
- Nếu không đủ 4 phần thì bỏ qua phiếu.
B6: Chuẩn hóa dữ liệu:
- Họ tên → title()
- Khóa học → title()
- Mã học viên → upper()
- Email → lower()
B7: Kiểm tra email:
- Nếu không chứa @ thì bỏ qua phiếu.
B8: Kiểm tra mã học viên:
- Nếu độ dài < 5 thì bỏ qua phiếu.
B9: Tạo mã xác nhận bằng:
- Mã học viên + "_" + tên khóa học viết hoa và thay khoảng trắng bằng "-".
B10: In phiếu đăng ký đã chuẩn hóa.
 """
# code
id="e7m2q4"
number_of_forms = int(input("Nhập số lượng phiếu đăng ký: "))

if number_of_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:

    for i in range(number_of_forms):

        print(f"\nNhập phiếu đăng ký thứ {i + 1}")

        raw_data = input("Nhập thông tin: ")

        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        confirm_code = (
            student_code + "_" +
            course_name.upper().replace(" ", "-")
        )

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")

