while True:
    count = int(input('Nhập số lượng phiếu đăng ký cần xử lý: '))

    if count <= 0:
        print('Số lượng phiếu đăng ký không hợp lệ')
        break
    
    
    for i in range(count):
        raw_data = input('Nhập dữ liệu thô (name | subject | id | email): ')
    
        students = raw_data.split('|')
        name = students[0].strip().title()
        subject = students[1].strip().title()
        id = students[2].strip().upper()
        email = students[3].strip().lower()
        
        if not len(students) == 4:
            print('Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này')
            continue
        
        if '@' not in email:
            print('Email không hợp lệ. Bỏ qua phiếu này!')
            continue
        
        if len(id) < 5:
            print('Mã học viên không hợp lệ. Bỏ qua phiếu này!')
            continue
        
        print(f'{name:<20} | {subject:<20} | {id:<10} | {email}')
    
    break
        
        
# 1. Phân tích Input/Output
# Input: Số nguyên n (số lượng phiếu) và chuỗi dữ liệu thô có định dạng Họ tên | Khóa học | Mã học viên | 
# Email.

# Output: Thông tin học viên đã chuẩn hóa (viết hoa chữ cái đầu, xóa khoảng trắng thừa, định dạng đúng) và 
# Mã xác nhận (cấu trúc Mã học viên_Khóa học).

# 2. Đề xuất giải pháp
# Xử lý chuỗi: Sử dụng .split('|') để tách dữ liệu, kết hợp .strip() để xóa khoảng trắng, .title() để 
# chuẩn hóa tên/khóa học, .upper() cho mã học viên và .lower() cho email.

# Kiểm tra tính hợp lệ: Sử dụng cấu trúc điều kiện if-else để kiểm tra độ dài mảng (đảm bảo đủ 4 phần), 
# kiểm tra sự tồn tại của ký tự @ trong email và độ dài tối thiểu của mã học viên.