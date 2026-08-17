import pytest

# Hàm cần kiểm tra (Function to be tested)
def add(a, b):
    return a + b

# Sử dụng decorator để truyền nhiều bộ dữ liệu vào hàm test
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),   # Test case 1: 1 + 2 = 3
        (7, 3, 10),  # Test case 2: 7 + 3 = 10
        (5, 5, 10),  # Test case 3: 5 + 5 = 10
    ]
)
def test_add(a, b, expected):
    # Mỗi bộ dữ liệu trong danh sách trên sẽ lần lượt được thay vào a, b, expected
    assert add(a, b) == expected, f"Test failed: The sum of {a} and {b} should be {expected}"