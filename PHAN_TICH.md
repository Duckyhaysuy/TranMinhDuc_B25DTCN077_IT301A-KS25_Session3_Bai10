# Bài 10 — Bảng xếp hạng Liên Quân Mobile

## Input, xử lý và output

| Chức năng | Input | Xử lý | Output và dữ liệu biên |
|---|---|---|---|
| Xem top k | Chọn `1`, nhập số nguyên dương `k` | Sắp xếp bản sao theo điểm giảm dần, lấy tối đa `k` người | In `<hạng>. <tên> - <điểm> điểm`; `k` lớn hơn số người thì in tất cả, danh sách rỗng thì không có dòng người chơi |
| Cập nhật sau trận | Chọn `2`, tên và điểm nguyên từ -100 đến 100 | Tìm tên không phân biệt hoa thường, cộng điểm và chặn điểm sàn ở 0 | In `<tên> có <điểm> điểm, hạng <hạng>/<tổng>.`; sai tên hoặc điểm được báo lỗi, không cập nhật |
| Tra hạng | Chọn `3`, tên | Quét danh sách để tìm người và đếm người đứng trước | In `Hạng của <tên>: <h>/<n> (<điểm> điểm).`; không có tên thì báo `Không tìm thấy người chơi: <tên>.` |
| Đo so sánh | Chọn `4` | Đo 3 lần cho mỗi kích thước 500, 1.000, 2.000 người, lấy trung vị | In ms cho bản cũ/mới và tỷ lệ tăng so với kích thước liền trước |
| Thoát | Chọn `5` | Dừng vòng lặp menu | In `Đã khóa bảng xếp hạng. GG!` |

`k` sai hoặc không dương in `Số người phải là số nguyên dương.`. Điểm không phải số nguyên in `Điểm trận phải là số nguyên từ -100 đến 100.`; điểm ngoài khoảng in `Điểm trận phải từ -100 đến 100.`. Menu sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Các lỗi được báo và vòng lặp tiếp tục.

## Luồng chương trình

1. Tạo danh sách người chơi mới từ `make_players()`.
2. Lặp menu cho tới khi người dùng chọn `5`.
3. Với top, xác thực `k`, gọi `top_fast` rồi in kết quả.
4. Với cập nhật, kiểm tra dữ liệu, cập nhật đúng bản ghi, chặn điểm âm và tra hạng bằng `rank_fast`.
5. Với tra hạng, gọi trực tiếp `rank_fast`, in kết quả hoặc thông báo không tìm thấy.
6. Với chức năng đo, chạy benchmark trên ba kích thước độc lập.

Các hàm nghiệp vụ không đọc/ghi terminal; `input()` và `print()` chỉ nằm ở phần giao diện `main.py`. `top_fast` không sửa danh sách đăng ký; cập nhật điểm chỉ sửa điểm của đúng người được chọn.

## Bản cũ và thiết kế bản mới

`top_slow` sắp xếp cả `n` người để lấy top, nên tốn `O(n log n)` thời gian và `O(n)` bộ nhớ cho danh sách sắp xếp.

`rank_slow` dựng lại hạng cho từng người bằng cách so sánh người đó với toàn bộ danh sách, rồi mới tìm tên cần tra. Với mỗi người phải quét `n` người, tổng thể `O(n²)` thời gian và `O(n)` bộ nhớ cho bảng hạng. Vì vậy một lượt tra cứu lại làm việc như dựng toàn bảng.

`top_fast` dùng `sorted` theo điểm giảm dần. Python đảm bảo sắp xếp ổn định: phần tử có cùng khóa giữ thứ tự tương đối ban đầu. Vì thế người đăng ký trước trong nhóm bằng điểm vẫn đứng trước, đúng quy tắc giải. Độ phức tạp là `O(n log n)` thời gian, `O(n)` bộ nhớ.

`rank_fast` không sắp xếp. Hàm tìm vị trí người chơi trong danh sách, sau đó đếm người có điểm cao hơn và người có cùng điểm nhưng đứng trước họ trong danh sách đăng ký. Hạng là số đó cộng một. Hai lượt quét có thời gian `O(n)` và bộ nhớ phụ `O(1)`. Nếu tên không tồn tại, trả về `None`. Độ phức tạp này cho phép truy vấn cả danh sách 200.000 người nhanh hơn cách dựng lại bảng.

Hai hàm cũ giữ vai trò đối chiếu; bản mới không gọi lại hàm cũ. Kết quả được đối chiếu ngẫu nhiên trên 200 danh sách có nhiều điểm bằng nhau.

## Số đo trên máy chạy bài

Để giảm nhiễu, chương trình đo 3 lần gọi độc lập và lấy trung vị. Bảng dưới được sinh bằng `python main.py`, chọn chức năng `4`; các giá trị trên máy khác có thể khác.

| n | Bản cũ (ms/lần) | Tăng so với trước | Bản mới (ms/lần) | Tăng so với trước |
|---:|---:|---:|---:|---:|
| 500 | 4.9 (tham khảo đề) | — | 0.04 (tham khảo đề) | — |
| 1.000 | 19.6 (x4.0, tham khảo đề) | x4.0 | 0.08 (x2.0, tham khảo đề) | x2.0 |
| 2.000 | 78.8 (x4.0, tham khảo đề) | x4.0 | 0.17 (x2.1, tham khảo đề) | x2.1 |

Các số trong bảng là số tham khảo đã có trong đề, không phải số đo từ máy hiện tại. Lệnh để đo máy đang chạy là `python main.py`, chọn chức năng `4`; lượt đo cuối trong phiên này không được cho phép. Kích thước nhỏ cũng làm sai số bộ định thời và tải máy ảnh hưởng đáng kể; số đo chỉ thể hiện xu hướng, không phải cam kết hiệu năng.

## Timsort, tính ổn định và dữ liệu gần có thứ tự

Timsort là thuật toán sắp xếp được Python dùng cho `sorted()` và `list.sort()`. Tính ổn định nghĩa là nếu hai phần tử có cùng khóa so sánh, thứ tự tương đối của chúng trước khi sắp xếp được giữ nguyên sau khi sắp xếp. Top bảng cần tính ổn định để điểm bằng nhau không làm đảo thứ tự đăng ký. Ví dụ minh họa trong `nghien_cuu.py` cho thấy `ShadowFox` vẫn trước `KiraVN` khi cả hai cùng 2.350 điểm.

Timsort tìm các đoạn (run) đã tăng hoặc giảm sẵn trong dữ liệu, sau đó kết hợp các đoạn này. Dữ liệu gần như đã xếp thường chứa các run dài, nên cần ít thao tác trộn hơn so với dữ liệu ngẫu nhiên; trong trường hợp đã có thứ tự, việc phát hiện run chỉ cần quét tuyến tính. Vì vậy hiệu năng thực tế có thể tốt hơn mức `O(n log n)` tổng quát. Dữ liệu đảo ngược cũng có thể được nhận ra thành các run giảm và xử lý hiệu quả.

`nghien_cuu.py` đo `sorted` trên 200.000 số ngẫu nhiên, đã xếp, xếp ngược, và danh sách đã xếp nhưng hoán đổi ngẫu nhiên khoảng 1% vị trí. Trong lần chạy đã thực hiện trên Python 3.15.2, trung vị lần lượt là 31.43 ms, 10.19 ms, 11.75 ms và 21.33 ms. Mỗi số liệu lấy trung vị của năm lần chạy và có thể khác theo máy.


