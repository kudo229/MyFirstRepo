import pytest

# Hàm cộng hai số bình thường
def add(x, y):
    return x + y

# Hàm dùng để kiểm tra (Test function)
def test_add():
    # Câu lệnh assert dùng để kiểm tra tính đúng đắn
    # Cấu trúc: assert <biểu thức so sánh>, "Thông báo nếu sai"
    assert add(7, 3) == 11, "Test failed: The sum of 7 and 3 should be 10"