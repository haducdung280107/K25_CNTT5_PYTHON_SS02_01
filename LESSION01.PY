heart_rate = input ('mời nhập chỉ số nhịp tim :')
print('--- emergency triage system ---')
if heart_rate >100 and heart_rate<120:
    print("priority : yellow - abnormal. monitor closely.")
elif heart_rate >120:
    print("priority: red - critical condition! immediate action required.")
elif heart_rate >60 and heart_rate<100:
    print("priority : green - stable. please wait in the lobby.")
else:
    print("priority: blue - bradycardia . require ultrasound.")

    print("Triage process complrted.")
'''
1 phân tích lỗi : luồng thực thi với heart_rate = 135 vào if heart_rate >100 and heart_rate<120 
bỏ qua không hợp lệ , vào elif heart_rate >120 hợp lệ in ra báo động đỏ 
Giải thích khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-else: dữ liệu
chạy từ điều kiện if xem có hợp lệ hay không nếu hợp lệ thì in thông báo nếu không hợp lệ
thì tiếp chạy xuống các elif và else để duyệt qua tuơng tự 
Nguyên nhân tại sao khối lệnh RED bị bỏ qua : vì ban đầu đk if đã được thoả mãn > 100 mà lại 
không có đk <120 nên đk elif đã bị qua.
'''