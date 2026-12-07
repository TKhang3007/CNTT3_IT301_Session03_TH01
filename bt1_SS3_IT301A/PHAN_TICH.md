# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output
| Chức năng |       Dữ liệu nhập (kiểu)           |         Kết quả in ra khi hợp lệ        | Thông báo trong các bẫy |
 1                        String                             Hiển thị danh sách                   Không có
 2                        String                          Hiển thị thêm đơn mới thành công      Báo ValueError với đúng thông báo trong docstring (mã trống, mã đã 
                                                                                                tồn tại,quận trống, tiền thu hộ không phải số nguyên không âm)
 3                        String                          Hiển thị tìm thấy đơn theo mã           Hiển thị báo lỗi không tìm thấy
 4                        String                             Hiển thị số đơn theo quận          Không tìm thấy đơn theo quận
 Menu                     String                            Hiển thị thông tin menu              Báo lỗi menu

## 2. Luồng chương trình
Bắt đầu chương trình, gọi hàm make_orders() để tạo danh sách đơn hàng ban đầu từ dữ liệu mẫu
Hiển thị menu chọn chức năng 1-5
Chọn chức năng:

    Chức năng 1:
    Hiển thị toàn bộ thông tin đơn hàng

    Chức năng 2:
    Nhập mã đơn mới
    Nhập tên người nhận
    Nhập quận
    Nhập tiền thu hộ
    Kiểm tra dữ liệu, nếu hợp lệ thì thêm đơn vào cuối danh sách và in thông báo thêm mới thành công
    Nếu không, giữ nguyên danh sách và hiển thị thông báo lỗi dúng với trường hợp sai

    Chức năng 3:
    Nhập mã đơn cần tìm
    Tìm mã đơn xem có tồn tại hay không (nếu có hiển thị mã đơn hàng cùng số lần so sánh mã)
    Thồng báo lỗi không tìm thấy mã

    Chức năng 4:
    Nhập tên quận (Không phân biệt hoa thường)
    Tìm thấy thì in tên quận cộng số đơn
    Không thấy thì hiển thị lỗi không tìm thấy

    Chức năng 5:
    Thoát chương trình

Tiếp tục lặp lại menu cho đến khi người dùng chọn chức năng 5
Kết thúc chương trình

## 3. Số lần so sánh của tra cứu
| Trường hợp |      5 đơn mẫu |         n đơn |
 Mã ở đầu               1               1
 Mã ở cuối              5               n
 Mã không có            5               n

## 4. Big-O
| Chức năng                             | Big-O thời gian |                   Lý do                                                                                             |
Xem danh sách và tính tổng tiền thu hộ         O(n)         Chương trình phải duyệt qua toàn bộ n đơn để in thông tin và cộng tiền thu hộ
Thêm đơn mới                                   O(n)         Cần duyệt danh sách để kiểm tra mã đơn có bị trùng hay không. Sau khi kiểm tra hợp lệ, thêm đơn vào cuối danh sách
Tra cứu đơn theo mã                            O(n)         Sử dụng tìm kiếm tuyến tính, kiểm tra lần lượt từng đơn cho đến khi tìm thấy hoặc duyệt hết danh sách
Đếm đơn theo quận                              O(n)         Phải duyệt qua toàn bộ n đơn để kiểm tra quận của từng đơn và đếm số đơn phù hợp