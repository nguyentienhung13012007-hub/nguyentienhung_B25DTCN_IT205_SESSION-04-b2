total=0
avg=0
count=0
for i in range(1,8):
    price=float(input(f'nhập doanh thu ngày {i}:'))
    total=total+price
    if price>=5000000:
        count+=1
avg=total/i

print('---báo cáo doanh thu tuần---')
print(f"tổng doanh thu {total} VND")
print(f"doanh thu trung bình mỗi ngày : {avg} VND")
print(f"số ngày đạt doanh thu mục tiêu : {count} ngày")