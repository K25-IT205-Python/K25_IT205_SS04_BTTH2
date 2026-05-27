total_revenue = 0
# Sử dụng vòng lập chạy đúng 7 lần để người dùng nhập vào doanh thu của từng ngày
# In rõ thôgn báo của từng ngày (Ngày 1 -> Ngày 7)
count = 1
for i in range(1, 8):
    revenue = int(input(f'Nhập doanh thu của ngày {i}: '))
    if (revenue >= 5000000):
        count += 1
    total_revenue += revenue

avg_revenue = total_revenue / 7
print(f'Tổng doanh thu của 7 ngày là :{total_revenue}VND')
print(f'Doanh thu trung bình hàng ngày là :{avg_revenue:.2f}VND')
print(f'Số ngày có doanh thu từ 5 triệu trở lên là :{count} ngày')