# =====================================================================
# PHẦN 1: PHÂN TÍCH INPUT/OUTPUT
# - Input: Danh sách `books` (chứa id, title, quantity). Có thể thiếu trường hoặc có giá trị âm.
# - Output: JSON Object gồm `message` và mảng `data` chứa các sách hợp lệ thỏa mãn điều kiện lọc.
# - Điều kiện xác định sách sắp hết hàng: Trường `quantity` tồn tại, `quantity >= 0` và `quantity <= 5`.
#
# PHẦN 2: ĐỀ XUẤT GIẢI PHÁP DUYỆT VÀ LỌC SÁCH
# - Giải pháp 1: Sử dụng vòng lặp `for` truyền thống kết hợp câu lệnh `if` bóc tách từng bẫy dữ liệu.
# - Giải pháp 2: Sử dụng `List Comprehension` lồng các điều kiện kiểm tra trên một dòng code.
#
# PHẦN 3: SO SÁNH VÀ LỰA CHỌN GIẢI PHÁP
# +----------------------+---------------------+----------------------+
# | Tiêu chí             | Vòng lặp for        | List comprehension   |
# +----------------------+---------------------+----------------------+
# | Độ dễ hiểu           | Cao (Từng bước rõ)  | Trung bình (Gộp dòng)|
# | Độ ngắn gọn          | Thấp                | Cao                  |
# | Dễ xử lý bẫy dữ liệu | Rất cao (Dễ debug)  | Thấp (Dễ rối cú pháp)|
# | Dễ bảo trì           | Cao                 | Trung bình           |
# +----------------------+---------------------+----------------------+
# * LỰA CHỌN: Chọn "Vòng lặp for" vì bài toán có nhiều bẫy dữ liệu phức tạp (thiếu trường, số âm).
#   Việc tách rõ các câu điều kiện giúp code tường minh, dễ kiểm soát và không bị sót lỗi logic.
#
# PHẦN 4: THIẾT KẾ CÁC BƯỚC XỬ LÝ (Mô tả luồng xử lý chi tiết trong hàm API)
# 1. Khởi tạo một danh sách rỗng `low_stock_books = []`.
# 2. Duyệt qua từng quyển sách `book` trong danh sách `books`.
# 3. Kiểm tra bẫy dữ liệu 1: Nếu `"quantity" not in book`, bỏ qua (continue).
# 4. Kiểm tra bẫy dữ liệu 2: Nếu `book["quantity"] < 0`, bỏ qua (continue).
# 5. Kiểm tra điều kiện nghiệp vụ: Nếu `book["quantity"] <= 5`, thêm sách vào `low_stock_books`.
# 6. Kiểm tra kết quả sau vòng lặp: Nếu `len(low_stock_books) == 0`, trả về message rỗng.
# 7. Ngược lại, trả về danh sách sách sắp hết hàng cùng message thành công.
# =====================================================================

from fastapi import FastAPI

app = FastAPI()

# Dữ liệu sách đầu vào (bao gồm cả các trường hợp bẫy dữ liệu)
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},                         # Bẫy 1: Thiếu quantity
    {"id": 7, "title": "Spring Boot", "quantity": -2}          # Bẫy 2: Quantity âm
]

# PHẦN 5: TRIỂN KHAI CODE
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    
    for book in books:
        # Bẫy dữ liệu 1: Sách bị thiếu trường quantity
        if "quantity" not in book:
            continue
            
        # Bẫy dữ liệu 2: Sách có quantity âm (không hợp lệ)
        if book["quantity"] < 0:
            continue
            
        # Quy tắc nghiệp vụ: Sách sắp hết hàng khi quantity <= 5
        if book["quantity"] <= 5:
            low_stock_books.append(book)
            
    # Ràng buộc: Nếu không có sách nào sắp hết hàng
    if len(low_stock_books) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về kết quả mong đợi
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }