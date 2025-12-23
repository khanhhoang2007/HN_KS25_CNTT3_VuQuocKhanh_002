def tinhTong(a, b):
    """
    Tính tổng của hai số.

    Args:
        a (int hoặc float): Số thứ nhất.
        b (int hoặc float): Số thứ hai.

    Returns:
        int hoặc float: Tổng của a và b.
    """
    return a + b


def tinhGiaiThua(n):
    """
    Tính giai thừa của một số nguyên dương.

    Args:
        n (int): Số nguyên dương cần tính giai thừa.

    Returns:
        int: Giai thừa của n (n! = 1 * 2 * 3 * ... * n).
    """
    if n == 0 or n == 1:
        return 1
    ketQua = 1
    for i in range(2, n + 1):
        ketQua *= i
    return ketQua


def kiemTraSoNguyenTo(n):
    """
    Kiểm tra xem một số có phải là số nguyên tố hay không.

    Args:
        n (int): Số nguyên cần kiểm tra.

    Returns:
        bool: True nếu n là số nguyên tố, False nếu không phải.
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def timSoLonNhat(mang):
    """
    Tìm số lớn nhất trong một mảng các số.

    Args:
        mang (list): Danh sách các số (int hoặc float).

    Returns:
        int hoặc float: Số lớn nhất trong mảng. Trả về None nếu mảng rỗng.
    """
    if not mang:
        return None
    return max(mang)


def daoNguocChuoi(chuoi):
    """
    Đảo ngược một chuỗi ký tự.

    Args:
        chuoi (str): Chuỗi ký tự cần đảo ngược.

    Returns:
        str: Chuỗi đã được đảo ngược.
    """
    return chuoi[::-1]


def demKyTu(chuoi, kyTu):
    """
    Đếm số lần xuất hiện của một ký tự trong chuỗi.

    Args:
        chuoi (str): Chuỗi ký tự cần kiểm tra.
        kyTu (str): Ký tự cần đếm (phải là chuỗi có độ dài 1).

    Returns:
        int: Số lần xuất hiện của ký tự trong chuỗi.
    """
    return chuoi.count(kyTu)


def sapXepTangDan(mang):
    """
    Sắp xếp mảng số theo thứ tự tăng dần.

    Args:
        mang (list): Danh sách các số (int hoặc float) cần sắp xếp.

    Returns:
        list: Mảng đã được sắp xếp theo thứ tự tăng dần.
    """
    return sorted(mang)


def tinhTrungBinh(mang):
    """
    Tính giá trị trung bình của các số trong mảng.

    Args:
        mang (list): Danh sách các số (int hoặc float).

    Returns:
        float: Giá trị trung bình của các số trong mảng. 
               Trả về 0 nếu mảng rỗng.
    """
    if not mang:
        return 0
    return sum(mang) / len(mang)


def kiemTraChuoiPalindrome(chuoi):
    """
    Kiểm tra xem một chuỗi có phải là palindrome hay không 
    (đọc xuôi và đọc ngược đều giống nhau).

    Args:
        chuoi (str): Chuỗi ký tự cần kiểm tra.

    Returns:
        bool: True nếu chuỗi là palindrome, False nếu không phải.
    """
    chuoiLoaiBoKhoangTrang = chuoi.replace(" ", "").lower()
    return chuoiLoaiBoKhoangTrang == chuoiLoaiBoKhoangTrang[::-1]


def chuyenDoiNhietDo(celsius):
    """
    Chuyển đổi nhiệt độ từ độ Celsius sang độ Fahrenheit.

    Args:
        celsius (float): Nhiệt độ theo độ Celsius.

    Returns:
        float: Nhiệt độ tương ứng theo độ Fahrenheit.
    """
    return (celsius * 9/5) + 32

