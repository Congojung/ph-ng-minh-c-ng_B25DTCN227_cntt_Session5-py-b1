# Phân tích lỗi:
# - Chương trình cũ duyệt vòng lặp ngoài theo tháng, vòng lặp trong theo chi nhánh.
# - Kết quả: báo cáo gom dữ liệu theo tháng, không gom theo từng chi nhánh.
# - Yêu cầu nghiệp vụ: phải duyệt vòng lặp ngoài theo chi nhánh, vòng lặp trong theo tháng.
# - Như vậy, mỗi chi nhánh sẽ hiển thị đủ 3 tháng liên tiếp, đúng cấu trúc mong muốn.

# Nhập số lượng chi nhánh
n_branch = int(input("Nhập số lượng chi nhánh: "))
n_month = 3  # cố định 3 tháng gần nhất

# Tạo mảng lưu doanh thu
doanh_thu = [[0]*n_month for _ in range(n_branch)]

# Nhập dữ liệu
for branch in range(n_branch):              # vòng lặp ngoài: chi nhánh
    for month in range(n_month):            # vòng lặp trong: tháng
        doanh_thu[branch][month] = float(
            input(f"Nhập doanh thu Chi nhánh {branch+1}, tháng {month+1}: ")
        )

# Hiển thị kết quả
print("\n-------------- Kết quả --------------")
for branch in range(n_branch):              # vòng lặp ngoài: chi nhánh
    for month in range(n_month):            # vòng lặp trong: tháng
        print(f"Chi nhánh {branch+1}, tháng {month+1}: {doanh_thu[branch][month]} triệu đồng")
