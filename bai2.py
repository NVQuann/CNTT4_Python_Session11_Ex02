"""
- dictionary có các key:
    employee_id, full_name, department, status
- employee[0]
    => sai vì dictionary không truy cập bằng index
    => đúng:
        employee["employee_id"]
- employee["name"]
    => sai key, key đúng là:
        employee["full_name"]
- employee["employee_status"] = "official"
    => sai key cập nhật.
    => đúng:
        employee["status"] = "official"
- employee.append(...)
    => dictionary không có append().
    => dúng:
        employee["base_salary"] = 15000000
- del employee["team"]
    => sai key.
    => Đúng:
        del employee["department"]
"""

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee.get("employee_id")

# Lấy họ tên nhân viên
full_name = employee.get("full_name")

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000


# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
 