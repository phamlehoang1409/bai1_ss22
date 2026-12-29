1. Input và Output của từng chức năng

Chức năng 1 Xem kho:
- Input: list items.
- Output: in từng dòng theo dạng <vị trí>. <mã> rồi tên, vị trí từ 0. Nếu kho rỗng thì in Kho trống.

Chức năng 2 Tra mã sản phẩm:
- Input: items và mã sản phẩm dạng chuỗi không phân biệt hoa thường.
- Output thường: tìm thấy in Tìm thấy <mã> cùng tên ở vị trí i và số lần xét; không thấy in Không có <mã> và số lần xét.
- Mã sai dạng: báo Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số.
- Bẫy 1 mã đầu và mã cuối: PNJ1003 tại vị trí 0 và PNJ1030 tại vị trí 6 đều tìm thấy sau 3 lần xét.
- Bẫy 2 mã không có: PNJ1020 nằm giữa, mã nhỏ hơn hoặc lớn hơn mọi mã đều báo không có, không lỗi chỉ số, không lặp mãi.
- Bẫy 3 kho rỗng: trả không có với 0 lần xét.

Chức năng 3 Thêm sản phẩm:
- Input: items, mã sản phẩm và tên từ 1 đến 30 ký tự.
- Output thường: dùng tìm kiếm nhị phân tìm vị trí chèn lo, chèn vào đúng chỗ để giữ thứ tự mã và in Đã thêm <mã> ở vị trí i.
- Bẫy 3 kho rỗng: thêm vào vị trí 0.
- Bẫy 4 giữ thứ tự và chặn lỗi: mã nhỏ nhất vào 0, mã lớn nhất vào cuối; mã sai dạng, mã trùng hoặc tên sai độ dài thì báo lỗi đúng câu chữ và không thêm gì.

Chức năng 4 Thoát:
- In Kho có <n> sản phẩm. Tạm biệt! rồi dừng chương trình.

Nhập menu sai:
- Báo lỗi chọn từ 1 đến 4 và in lại menu, không dừng chương trình.

Bẫy 5 giờ cao điểm:
- 20.000 lần tra trên 9.000 mã xong trong khoảng 0.106 giây, mỗi lần tối đa 14 lần xét; không dùng bisect, in hay index.

2. Luồng chương trình

- Khởi tạo items bằng make_stock.
- Lặp vô hạn: in menu, đọc lựa chọn.
- Chọn 1: gọi show_stock in toàn bộ kho.
- Chọn 2: đọc mã, gọi lookup_product và in kết quả hoặc lỗi.
- Chọn 3: đọc mã và tên, gọi add_product và in kết quả hoặc lỗi.
- Chọn 4: in số sản phẩm và thoát.
- Chọn sai: báo lỗi và quay lại menu.

3. Giải thuật tìm kiếm nhị phân, lưu đồ và chạy tay

B1: Chuẩn hóa mã cần tìm; đặt lo = 0, hi = độ dài items - 1, steps = 0.
B2: Nếu lo > hi thì dừng và trả về -1 cùng steps.
B3: Tính mid = lo + hi chia lấy nguyên cho 2; tăng steps thêm 1.
B4: So items[mid] với code; bằng thì trả về mid cùng steps; nhỏ hơn thì đặt lo = mid + 1; lớn hơn thì đặt hi = mid - 1; quay lại B2.

Lưu đồ:
Bắt đầu -> lo = 0, hi = n - 1, steps = 0 -> lo <= hi?
  Nếu sai -> Trả -1, steps -> Kết thúc
  Nếu đúng -> mid = lo + hi // 2, steps += 1 -> items[mid] == code?
    Nếu đúng -> Trả mid, steps -> Kết thúc
    Nếu sai -> items[mid] < code?
      Nếu đúng -> lo = mid + 1 -> Quay lại kiểm tra lo <= hi
      Nếu sai -> hi = mid - 1 -> Quay lại kiểm tra lo <= hi

Chạy tay trên 7 mã mẫu:
- Tra PNJ1003:
  Lần 1: lo = 0, hi = 6, mid = 3, mã PNJ1017 > PNJ1003 nên hi = 2.
  Lần 2: lo = 0, hi = 2, mid = 1, mã PNJ1008 > PNJ1003 nên hi = 0.
  Lần 3: lo = 0, hi = 0, mid = 0, mã PNJ1003 khớp -> tìm thấy vị trí 0 sau 3 lần xét.
- Tra PNJ1030:
  Lần 1: lo = 0, hi = 6, mid = 3, mã PNJ1017 < PNJ1030 nên lo = 4.
  Lần 2: lo = 4, hi = 6, mid = 5, mã PNJ1026 < PNJ1030 nên lo = 6.
  Lần 3: lo = 6, hi = 6, mid = 6, mã PNJ1030 khớp -> tìm thấy vị trí 6 sau 3 lần xét.
- Tra PNJ1020:
  Lần 1: lo = 0, hi = 6, mid = 3, mã PNJ1017 < PNJ1020 nên lo = 4.
  Lần 2: lo = 4, hi = 6, mid = 5, mã PNJ1026 > PNJ1020 nên hi = 4.
  Lần 3: lo = 4, hi = 4, mid = 4, mã PNJ1021 > PNJ1020 nên hi = 3 -> dừng khi lo = 4 > hi = 3, không có sau 3 lần xét.

4. Vì sao phải là lo <= hi và vì sao vòng lặp luôn dừng

- Thử lo < hi với PNJ1003:
  Lần 1: lo = 0, hi = 6, mid = 3, mã PNJ1017 nên hi = 2.
  Lần 2: lo = 0, hi = 2, mid = 1, mã PNJ1008 nên hi = 0.
  Đến đây lo = 0 và hi = 0 nên điều kiện lo < hi bị sai, vòng lặp dừng luôn và bỏ sót phần tử duy nhất ở vị trí 0, báo sai là không có PNJ1003.
- Vì vậy phải dùng lo <= hi để xét cả đoạn còn đúng 1 phần tử.
- Vòng lặp luôn dừng vì mỗi lần chưa thấy đều loại ít nhất mid khỏi đoạn nhờ lo = mid + 1 hoặc hi = mid - 1, làm độ dài đoạn giảm chặt nên chắc chắn sẽ tới lúc lo > hi.

5. Số lần xét tối đa và Big-O

- Với n mã, số lần xét nhiều nhất là phần nguyên của log cơ số 2 của n cộng thêm 1. Ví dụ n = 7 tối đa 3 lần; n = 9000 tối đa 14 lần.
- Big-O của tra cứu: O của log n thời gian, O của 1 bộ nhớ phụ.
- Big-O của thêm sản phẩm: tìm vị trí chèn tốn O của log n, nhưng lệnh chèn vào giữa list phải dịch các phần tử phía sau tốn O của n, nên tổng thời gian là O của n.
