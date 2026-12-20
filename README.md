# Học Triết · 306102

Website tĩnh học Triết học Mác–Lênin, triển khai bằng GitHub Pages.

## Website

Website Pages:

**https://nguyenminhhieu19nht.github.io/triethocmc/**

## Nội dung

- Học tập theo chương, bài giải thích và câu tự kiểm tra.
- Luyện câu hỏi, thi thử tính giờ, lịch sử và xem lại lời giải.
- Bài tập, thư viện, báo cáo, giao diện sáng/xám/tối và cỡ chữ.
- Website không cần build step. GitHub Pages phục vụ trực tiếp các tệp tĩnh ở thư mục gốc nhánh `master`; push mới sẽ tự cập nhật trang.

Tiến độ cần thiết để hiển thị báo cáo được lưu mặc định trong `localStorage` của trình duyệt hiện tại; ứng dụng không ghi nhật ký sự kiện sử dụng và không gửi dữ liệu lên máy chủ. Người học có thể xóa toàn bộ dữ liệu trong **Cài đặt**. Để chuyển thiết bị, dùng **Tải bản sao** và **Nhập bản sao**; nhập sẽ thay thế dữ liệu trên thiết bị mới sau khi xác nhận. Góp ý cũng chỉ lưu cục bộ.

## Phạm vi học liệu và nguồn

Khung chương được đối chiếu với `Lý thuyết/E-learning/KBGD_HP_306102.pdf` (kịch bản dạy học kết hợp, 5 trang): Chương 1 (6 tiết), Chương 2 (18 tiết), và Chương 3 (6 tiết trực tiếp + 15 tiết trực tuyến cấp độ 1). Chương 2 gồm vật chất–ý thức, phép biện chứng duy vật và lý luận nhận thức. Chương 3 còn có hình thái kinh tế–xã hội, giai cấp–dân tộc, nhà nước–cách mạng, tồn tại–ý thức xã hội và triết học về con người.

Các bài mới hiện là phần giải thích nhập môn do dự án biên soạn dựa theo khung đề cương; chưa thay cho slide/giáo trình chi tiết và chưa được giảng viên duyệt. Các câu hỏi mẫu cần được kiểm tra đáp án, thuật ngữ và phạm vi thi trước khi coi là ngân hàng ôn tập chính thức. Tài liệu nguồn không được phân phối trong repo này.


## Giao diện và khả năng đọc

Người học có thể chọn 5 theme, 8 kiểu chữ, 5 nền, 4 mức độ đậm và cỡ chữ từ 85% đến 160%. Một số phông phụ thuộc phông chữ có sẵn trên thiết bị; khi thiếu, trình duyệt dùng phông dự phòng.

## Cấu trúc triển khai

Ứng dụng có một bản ở thư mục gốc và một bản sao tương thích GitHub Pages trong `triethocmc/`. Khi cập nhật mã, cần đồng bộ cả hai thư mục. Cả hai đều là trang tĩnh, không có Firebase hoặc chức năng đăng nhập.
