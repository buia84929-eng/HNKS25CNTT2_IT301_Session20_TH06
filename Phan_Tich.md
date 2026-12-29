Phân tích và thiết kế: tra bưu gửi VNPost

1. Input / Output
- Chức năng 1 – Xem bưu gửi
Dữ liệu nhập: Không có
Kết quả: In danh sách số hiệu theo thứ tự tăng dần, kèm vị trí từ 0

- Chức năng 2 – Nhận bưu gửi
Dữ liệu nhập: Một số hiệu EMS
Kết quả: Thêm số hiệu vào list và set, in vị trí vừa chèn
Bẫy: Sai định dạng báo Lỗi: Số hiệu phải có dạng EE, 9 chữ số, VN; trùng báo Lỗi: Số hiệu đã có: ...

- Chức năng 3 – Phát xong
Dữ liệu nhập: Một số hiệu EMS
Kết quả: Xóa số hiệu khỏi cả list và set
Bẫy: Không tồn tại báo Lỗi: Không có số hiệu: ...

- Chức năng 4 – Kiểm tra hàng loạt
Dữ liệu nhập: Nhiều số hiệu, cách nhau bằng dấu phẩy hoặc khoảng trắng
Kết quả: In số lượng có trong kho và danh sách số hiệu còn thiếu
Bẫy: Có số hiệu sai định dạng thì báo lỗi; danh sách rỗng báo Lỗi: Chưa nhập số hiệu nào

- Chức năng 5 – Đo so sánh
Dữ liệu nhập: Không có
Kết quả: Đo thời gian tìm kiếm và bộ nhớ của list, set với 100.000, 200.000 và 400.000 số hiệu

- Chức năng 6 – Thoát
Dữ liệu nhập: Lựa chọn 6
Kết quả: Kết thúc chương trình

2. Luồng chương trình
- Khởi tạo Tracker với danh sách số hiệu ban đầu
- Hiển thị menu và nhận lựa chọn từ người dùng
- Thực hiện chức năng tương ứng
- Kiểm tra định dạng và dữ liệu trước khi thay đổi
- Sau mỗi thao tác, đảm bảo codes == sorted(code_set)
- Nếu xảy ra lỗi, in thông báo và tiếp tục hiển thị menu
- Chọn 6 thì kết thúc chương trình

3. has_list và deliver: giải thuật, chạy tay
- Hàm has_list:
    Sử dụng bisect_left để tìm vị trí có thể chèn số hiệu
    Nếu vị trí nhỏ hơn độ dài list và phần tử tại vị trí đó bằng số hiệu cần tìm thì trả về True
    Ngược lại trả về False
    Không sử dụng toán tử in hoặc vòng lặp

- Ví dụ:
    List: [EE100200301VN, EE100200315VN, EE100200342VN]
    Tìm EE100200315VN: vị trí 1, phần tử trùng khớp nên trả về True
    Tìm EE100200500VN: vị trí 3, bằng độ dài list nên trả về False

- Hàm deliver:
    Kiểm tra định dạng số hiệu
    Dùng bisect_left tìm vị trí cần xóa
    Kiểm tra phần tử tại vị trí đó có đúng số hiệu không
    Nếu không có thì báo lỗi
    Nếu có thì xóa khỏi list và set

- Ví dụ:
    List: [EE100200301VN, EE100200315VN, EE100200342VN]
    Phát EE100200315VN: tìm được vị trí 1, xóa phần tử tại vị trí 1 và xóa khỏi set
    Phát EE100200500VN: vị trí tìm được là 3, bằng độ dài list nên không xóa và báo lỗi

4. Số đo và Big-O
- Phiên bản Python, máy đo : Python 3.12.10, Windows 11
- Kết quả đo:
  100000: List = 38.2 ms, Set = 2.1 ms, List = 782 KB, Set = 4096 KB
  200000: List = 60.9 ms, Set = 2.6 ms, List = 1586 KB, Set = 8192 KB
  400000: List = 76.1 ms, Set = 3.4 ms, List = 3215 KB, Set = 16384 KB
- Big-O:
  Tìm kiếm bằng list: O(log n)
  Tìm kiếm bằng set: O(1) trung bình
  Thêm/xóa list: O(n)
  Thêm/xóa set: O(1) trung bình

5. Chọn list hay set
- Chọn list khi cần hiển thị dữ liệu theo thứ tự tăng dần, tìm số hiệu kế tiếp và tiết kiệm bộ nhớ
- Chọn set khi cần tra cứu nhanh với số lượng lớn
- Đề xuất: Bưu cục nên sử dụng kết hợp cả list và set. List phục vụ hiển thị, sắp xếp; set phục vụ tra cứu nhanh. Hai cấu trúc phải luôn được cập nhật đồng thời để tránh sai lệch dữ liệu
