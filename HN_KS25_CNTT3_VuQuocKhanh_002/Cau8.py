"""
Bài tập: Xử lý Dictionary an toàn - Tránh lỗi KeyError
Chương trình quản lý thông tin người dùng với xử lý lỗi đầy đủ
"""

def lay_thong_tin_an_toan(user_dict, key, gia_tri_mac_dinh="Không có thông tin"):
    """
    Lấy thông tin từ dictionary một cách an toàn, tránh lỗi KeyError.
    
    Args:
        user_dict (dict): Dictionary chứa thông tin người dùng
        key (str): Key cần lấy giá trị
        gia_tri_mac_dinh (str): Giá trị trả về nếu key không tồn tại
    
    Returns:
        Giá trị của key hoặc giá trị mặc định
    """
    return user_dict.get(key, gia_tri_mac_dinh)


def hien_thi_thong_tin_user(user_dict):
    """
    Hiển thị thông tin người dùng một cách an toàn.
    
    Args:
        user_dict (dict): Dictionary chứa thông tin người dùng
    """
    print("=" * 50)
    print("THÔNG TIN NGƯỜI DÙNG")
    print("=" * 50)
    
    # Sử dụng .get() để tránh KeyError
    print(f"Họ tên: {lay_thong_tin_an_toan(user_dict, 'name', 'Chưa cập nhật')}")
    print(f"Vai trò: {lay_thong_tin_an_toan(user_dict, 'role', 'Chưa xác định')}")
    print(f"Email: {lay_thong_tin_an_toan(user_dict, 'email', 'Chưa có email')}")
    print(f"Điện thoại: {lay_thong_tin_an_toan(user_dict, 'phone', 'Chưa có số điện thoại')}")
    print(f"Địa chỉ: {lay_thong_tin_an_toan(user_dict, 'address', 'Chưa có địa chỉ')}")
    print("=" * 50)


def cap_nhat_thong_tin(user_dict, key, value):
    """
    Cập nhật thông tin vào dictionary.
    
    Args:
        user_dict (dict): Dictionary cần cập nhật
        key (str): Key cần cập nhật
        value: Giá trị mới
    """
    user_dict[key] = value
    print(f"✓ Đã cập nhật {key}: {value}")


def kiem_tra_key_ton_tai(user_dict, key):
    """
    Kiểm tra xem key có tồn tại trong dictionary không.
    
    Args:
        user_dict (dict): Dictionary cần kiểm tra
        key (str): Key cần kiểm tra
    
    Returns:
        bool: True nếu key tồn tại, False nếu không
    """
    return key in user_dict


# ========== CHƯƠNG TRÌNH CHÍNH ==========

if __name__ == "__main__":
    # Tạo dictionary người dùng ban đầu (chỉ có 2 key)
    user = {"name": "Nam", "role": "admin"}
    
    print("\n[1] Hiển thị thông tin ban đầu:")
    hien_thi_thong_tin_user(user)
    
    print("\n[2] Kiểm tra các key có tồn tại không:")
    keys_to_check = ["name", "email", "phone", "role"]
    for key in keys_to_check:
        if kiem_tra_key_ton_tai(user, key):
            print(f"  ✓ Key '{key}' tồn tại: {user[key]}")
        else:
            print(f"  ✗ Key '{key}' không tồn tại")
    
    print("\n[3] Cập nhật thêm thông tin:")
    cap_nhat_thong_tin(user, "email", "nam@example.com")
    cap_nhat_thong_tin(user, "phone", "0123456789")
    cap_nhat_thong_tin(user, "address", "123 Đường ABC, Quận XYZ")
    
    print("\n[4] Hiển thị thông tin sau khi cập nhật:")
    hien_thi_thong_tin_user(user)
    
    print("\n[5] Ví dụ sử dụng .get() với các trường hợp khác nhau:")
    print(f"  - user.get('name'): {user.get('name')}")
    print(f"  - user.get('email'): {user.get('email')}")
    print(f"  - user.get('age'): {user.get('age')}  # Trả về None")
    print(f"  - user.get('age', 0): {user.get('age', 0)}  # Trả về giá trị mặc định")
    
    print("\n[6] So sánh cách truy cập an toàn vs không an toàn:")
    print("  Cách AN TOÀN (không lỗi):")
    print(f"    user.get('website'): {user.get('website', 'Chưa có website')}")
    
    print("\n  Cách KHÔNG AN TOÀN (sẽ lỗi KeyError):")
    print("    user['website']  # ← Sẽ báo lỗi nếu key không tồn tại")
    print("    # Code trên sẽ gây lỗi: KeyError: 'website'")
    
    print("\n" + "=" * 50)
    print("KẾT LUẬN:")
    print("=" * 50)
    print("Luôn sử dụng .get() hoặc kiểm tra 'key in dict'")
    print("trước khi truy cập dictionary để tránh lỗi KeyError!")
    print("=" * 50)

