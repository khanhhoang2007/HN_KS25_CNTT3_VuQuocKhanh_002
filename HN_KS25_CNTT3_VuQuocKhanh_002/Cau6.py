"""
Thuật toán Sắp xếp Nổi bọt (Bubble Sort)
Giảng dạy Thuật toán và Cấu trúc dữ liệu
"""


def bubble_sort(arr):
    """
    Sắp xếp một danh sách số nguyên theo thứ tự tăng dần bằng thuật toán Bubble Sort.
    
    Args:
        arr (list): Danh sách các số nguyên cần sắp xếp
    
    Returns:
        list: Danh sách đã được sắp xếp theo thứ tự tăng dần
    """
    # Tạo bản sao của mảng để không thay đổi mảng gốc
    n = len(arr)
    arr = arr.copy()
    
    # Vòng lặp ngoài: duyệt qua từng phần tử trong mảng
    # Sau mỗi lần lặp, phần tử lớn nhất sẽ "nổi" lên cuối mảng
    for i in range(n):
        # Biến flag để tối ưu: nếu không có sự đổi chỗ nào, mảng đã được sắp xếp
        swapped = False
        
        # Vòng lặp trong: so sánh các cặp phần tử liền kề
        # Giảm dần phạm vi so sánh vì phần tử cuối đã được sắp xếp
        for j in range(0, n - i - 1):
            # So sánh phần tử hiện tại với phần tử kế tiếp
            if arr[j] > arr[j + 1]:
                # Nếu phần tử trước lớn hơn phần tử sau, đổi chỗ chúng
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # Nếu không có sự đổi chỗ nào trong lần lặp này, mảng đã được sắp xếp
        # Có thể dừng sớm để tối ưu
        if not swapped:
            break
    
    return arr


# ========== VÍ DỤ MINH HỌA ==========

if __name__ == "__main__":
    print("=" * 60)
    print("VÍ DỤ MINH HỌA THUẬT TOÁN BUBBLE SORT")
    print("=" * 60)
    
    # Ví dụ 1: Mảng số nguyên ngẫu nhiên
    print("\nVí dụ 1: Mảng ngẫu nhiên")
    arr1 = [64, 34, 25, 12, 22, 11, 90]
    print(f"Mảng ban đầu: {arr1}")
    sorted_arr1 = bubble_sort(arr1)
    print(f"Mảng sau sắp xếp: {sorted_arr1}")
    
    # Ví dụ 2: Mảng đã được sắp xếp (trường hợp tốt nhất)
    print("\nVí dụ 2: Mảng đã được sắp xếp")
    arr2 = [1, 2, 3, 4, 5]
    print(f"Mảng ban đầu: {arr2}")
    sorted_arr2 = bubble_sort(arr2)
    print(f"Mảng sau sắp xếp: {sorted_arr2}")
    
    # Ví dụ 3: Mảng sắp xếp ngược (trường hợp xấu nhất)
    print("\nVí dụ 3: Mảng sắp xếp ngược")
    arr3 = [5, 4, 3, 2, 1]
    print(f"Mảng ban đầu: {arr3}")
    sorted_arr3 = bubble_sort(arr3)
    print(f"Mảng sau sắp xếp: {sorted_arr3}")
    
    # Ví dụ 4: Mảng có phần tử trùng lặp
    print("\nVí dụ 4: Mảng có phần tử trùng lặp")
    arr4 = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    print(f"Mảng ban đầu: {arr4}")
    sorted_arr4 = bubble_sort(arr4)
    print(f"Mảng sau sắp xếp: {sorted_arr4}")


# ============================================================================
# GIẢI THÍCH THUẬT TOÁN BUBBLE SORT
# ============================================================================

"""
CẤP ĐỘ 1: NGƯỜI MỚI BẮT ĐẦU (BEGINNER)

Bubble Sort hoạt động giống như việc sắp xếp các quả bóng theo kích thước.

Hãy tưởng tượng bạn có một dãy quả bóng với các kích thước khác nhau. Thuật toán 
bắt đầu từ đầu dãy và so sánh từng cặp quả bóng liền kề. Nếu quả bóng bên trái 
lớn hơn quả bóng bên phải, bạn đổi chỗ chúng. Sau đó, bạn tiếp tục so sánh cặp 
tiếp theo.

Sau một lượt duyệt qua toàn bộ dãy, quả bóng lớn nhất sẽ "nổi" lên cuối dãy (giống 
như bong bóng nổi lên mặt nước, đó là lý do có tên "Bubble Sort"). Bạn lặp lại 
quá trình này, nhưng lần sau chỉ cần xét các quả bóng còn lại (bỏ qua quả bóng 
lớn nhất đã ở cuối).

Ví dụ với mảng [5, 2, 8, 1]:
- Lượt 1: So sánh 5 và 2 → đổi chỗ → [2, 5, 8, 1]
         So sánh 5 và 8 → không đổi → [2, 5, 8, 1]
         So sánh 8 và 1 → đổi chỗ → [2, 5, 1, 8] (số 8 đã nổi lên cuối)
- Lượt 2: So sánh 2 và 5 → không đổi → [2, 5, 1, 8]
         So sánh 5 và 1 → đổi chỗ → [2, 1, 5, 8] (số 5 đã ở đúng vị trí)
- Lượt 3: So sánh 2 và 1 → đổi chỗ → [1, 2, 5, 8] (hoàn thành)


CẤP ĐỘ 2: SINH VIÊN NĂM HAI (INTERMEDIATE)

Bubble Sort là thuật toán sắp xếp so sánh tại chỗ (in-place comparison sort).

Cơ chế hoạt động:
- Vòng lặp ngoài (i từ 0 đến n-1): Đảm bảo mỗi phần tử được xét đúng vị trí
- Vòng lặp trong (j từ 0 đến n-i-2): So sánh các cặp phần tử liền kề
  + Phạm vi so sánh giảm dần vì sau mỗi lượt, phần tử lớn nhất đã ở cuối
  + Nếu arr[j] > arr[j+1], thực hiện swap (đổi chỗ)
- Tối ưu: Sử dụng biến swapped để phát hiện mảng đã được sắp xếp và dừng sớm

Độ phức tạp thời gian:
- Trường hợp xấu nhất: O(n²) - khi mảng sắp xếp ngược, cần n(n-1)/2 lần so sánh
- Trường hợp tốt nhất: O(n) - khi mảng đã được sắp xếp, chỉ cần 1 lượt duyệt
- Trường hợp trung bình: O(n²)

Độ phức tạp không gian: O(1) - chỉ sử dụng một số biến phụ, không cần thêm bộ nhớ

Ưu điểm:
- Dễ hiểu và dễ triển khai
- Không cần thêm bộ nhớ (in-place)
- Ổn định (stable) - giữ nguyên thứ tự các phần tử bằng nhau

Nhược điểm:
- Hiệu năng kém với dữ liệu lớn do độ phức tạp O(n²)
- Số lần so sánh và đổi chỗ nhiều ngay cả khi mảng gần như đã được sắp xếp


CẤP ĐỘ 3: CHUYÊN GIA (EXPERT)

Phân tích hiệu năng và so sánh:

Bubble Sort có độ phức tạp thời gian trung bình và xấu nhất là O(n²), khiến nó 
kém hiệu quả so với các thuật toán sắp xếp hiện đại. Ngay cả với tối ưu hóa 
(early termination), hiệu năng vẫn không cạnh tranh được.

So sánh với các thuật toán khác:

1. Selection Sort (O(n²)):
   - Cả hai đều có độ phức tạp O(n²)
   - Selection Sort thực hiện ít lần swap hơn (chỉ n-1 lần)
   - Bubble Sort có thể dừng sớm nếu mảng đã được sắp xếp

2. Insertion Sort (O(n²) worst case, O(n) best case):
   - Insertion Sort hiệu quả hơn với dữ liệu gần như đã được sắp xếp
   - Insertion Sort thường nhanh hơn trong thực tế do ít thao tác hơn
   - Cả hai đều ổn định và in-place

3. Quick Sort (O(n log n) average, O(n²) worst case):
   - Quick Sort nhanh hơn đáng kể với O(n log n) trung bình
   - Bubble Sort đơn giản hơn nhưng chậm hơn nhiều lần

4. Merge Sort (O(n log n) worst case):
   - Merge Sort đảm bảo O(n log n) trong mọi trường hợp
   - Nhưng cần thêm bộ nhớ O(n), không phải in-place

Lý do Bubble Sort hiếm khi được sử dụng trong thực tế:

1. Hiệu năng kém: Với n = 1000, Bubble Sort cần khoảng 500,000 lần so sánh, 
   trong khi Quick Sort chỉ cần khoảng 10,000 lần.

2. Không phù hợp với dữ liệu lớn: Thời gian thực thi tăng theo bình phương 
   kích thước dữ liệu, không khả thi cho production.

3. Có các lựa chọn tốt hơn: Python sử dụng Timsort (hybrid của Merge Sort và 
   Insertion Sort) với độ phức tạp O(n log n), nhanh hơn hàng trăm lần.

Khi nào nên sử dụng Bubble Sort:

- Giảng dạy: Dễ hiểu, minh họa rõ ràng khái niệm sắp xếp
- Dữ liệu rất nhỏ (n < 10): Overhead của thuật toán phức tạp có thể lớn hơn
- Mảng gần như đã được sắp xếp và cần thuật toán đơn giản
- Hệ thống nhúng với tài nguyên hạn chế và cần code đơn giản

Kết luận: Bubble Sort là công cụ giáo dục tuyệt vời nhưng không phù hợp cho 
ứng dụng thực tế. Trong production, nên sử dụng các thuật toán như Quick Sort, 
Merge Sort, hoặc Timsort (built-in của Python).
"""

