# Khởi tạo danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# 1. Thêm "GE004" vào cuối danh sách
delivery_orders.append("GE004")

# 2. Chèn "GE000" vào đầu danh sách (Đơn hỏa tốc)
delivery_orders.insert(0, "GE000")

# 3. Sửa mã "GE002" thành "GE002-UPDATED" (Cập nhật qua index chính xác là 2)
delivery_orders[2] = "GE002-UPDATED"

# 4. Xoá đơn hàng bị hủy theo giá trị chuỗi
delivery_orders.remove("GE003-CANCEL")

# 5. Lấy đơn hàng cuối cùng ra và lưu vào biến để bàn giao
transferred_order = delivery_orders.pop()

# In kết quả ra màn hình theo đúng yêu cầu hệ thống
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)