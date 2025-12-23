def count_vowels(s):
    """
    Hàm đếm số lượng nguyên âm (a, e, i, o, u) trong một chuỗi ký tự.
    
    Tham số:
        s (str): Chuỗi ký tự cần đếm nguyên âm
    
    Trả về:
        int: Tổng số nguyên âm có trong chuỗi (không phân biệt chữ hoa/thường)
    """
    # Chuyển đổi chuỗi về chữ thường để không phân biệt hoa/thường
    s_lower = s.lower()
    
    # Định nghĩa danh sách các nguyên âm cần đếm
    vowels = ['a', 'e', 'i', 'o', 'u']
    
    # Khởi tạo biến đếm số lượng nguyên âm
    count = 0
    
    # Duyệt qua từng ký tự trong chuỗi đã chuyển về chữ thường
    for char in s_lower:
        # Kiểm tra xem ký tự hiện tại có phải là nguyên âm không
        if char in vowels:
            # Nếu là nguyên âm, tăng biến đếm lên 1
            count += 1
    
    # Trả về tổng số nguyên âm đã đếm được
    return count


# ========== VÍ DỤ MINH HỌA ==========

# Ví dụ 1: Chuỗi chứa cả chữ hoa và chữ thường
print("Ví dụ 1:")
text1 = "Hello World"
result1 = count_vowels(text1)
print(f"Chuỗi: '{text1}'")
print(f"Số lượng nguyên âm: {result1}")
print()  # In dòng trống để phân cách

# Ví dụ 2: Chuỗi chỉ chứa chữ hoa
print("Ví dụ 2:")
text2 = "AEIOU"
result2 = count_vowels(text2)
print(f"Chuỗi: '{text2}'")
print(f"Số lượng nguyên âm: {result2}")
print()

# Ví dụ 3: Chuỗi có số và ký tự đặc biệt
print("Ví dụ 3:")
text3 = "Python Programming 2024!"
result3 = count_vowels(text3)
print(f"Chuỗi: '{text3}'")
print(f"Số lượng nguyên âm: {result3}")
print()

# Ví dụ 4: Chuỗi không chứa nguyên âm
print("Ví dụ 4:")
text4 = "xyz 123"
result4 = count_vowels(text4)
print(f"Chuỗi: '{text4}'")
print(f"Số lượng nguyên âm: {result4}")
print()

# Ví dụ 5: Nhập từ người dùng
print("Ví dụ 5: Nhập chuỗi từ người dùng")
user_input = input("Nhập vào một chuỗi ký tự: ")
result5 = count_vowels(user_input)
print(f"Chuỗi bạn vừa nhập: '{user_input}'")
print(f"Số lượng nguyên âm: {result5}")

