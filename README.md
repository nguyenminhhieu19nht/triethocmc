# Học Triết · 306102

Website tĩnh học Triết học Mác–Lênin, triển khai bằng GitHub Pages.

## Website

Website Pages:

**https://nguyenminhhieu19nht.github.io/triethocmc/**

## Yêu cầu và chức năng hiện có

| Yêu cầu | Tình trạng thực tế |
| --- | --- |
| Học theo đề cương, bài học và câu tự kiểm tra | Có 20 bài thuộc 3 chương; nội dung giải thích nhập môn có đối chiếu slide, kèm câu hỏi kiểm tra trong bài. Một số phần vẫn cần giáo trình chi tiết. |
| Luyện tập theo chương, mức độ và trộn câu/đáp án | Có với 20 câu mẫu; câu trả lời được lưu cục bộ, lời giải được cung cấp sẵn trong nội dung ứng dụng. |
| Bài tập vận dụng | Có 4 bài tập mẫu, lưu dấu hoàn thành trên thiết bị. |
| Thư viện tra cứu | Có tìm kiếm và lọc theo chương từ bài học và ngân hàng 20 câu hỏi cục bộ. |
| Bộ đề, tính giờ, nộp bài và xem lại | Có lượt thi thử 25 phút; mỗi lượt lấy tối đa 6 câu mẫu theo nhóm chương do website sắp xếp. Đây không phải kỳ thi chính thức và không xác nhận phạm vi giữa kỳ/cuối kỳ. |
| Báo cáo tiến độ | Có tổng hợp bài, câu luyện, câu đúng, lượt thi và biểu đồ ngày trong tuần hiện tại. |
| Cài đặt đọc, xóa tiến độ, chuyển thiết bị | Có 5 theme, 8 kiểu chữ, 5 nền, 4 mức đậm, cỡ chữ 85–160%, xóa dữ liệu và backup/restore JSON. |
| Góp ý tới người soạn | Chưa gửi lên mạng; biểu mẫu chỉ lưu cục bộ trên trình duyệt hiện tại. |
| Firebase và đồng bộ tự động | Chưa triển khai. Repo không có Firebase project config, Auth setup hay Firestore Rules đã xác minh. |
| Compiler an toàn | Chưa có backend chạy mã; không mô phỏng compiler bằng giao diện. |

Ứng dụng là website tĩnh, không cần build step. GitHub Pages phục vụ tệp ở thư mục gốc nhánh `master`. Tối đa 500 sự kiện gần nhất được lưu trong `localStorage` của trình duyệt hiện tại và nằm trong bản sao JSON. Các loại sự kiện gồm `app_open` (mở ứng dụng), `view_open` (mở màn hình), `lesson_open`, `lesson_check`, `lesson_complete`, `question_answer` (câu luyện) và `mock_exam_submit`. Lịch sử sự kiện chưa có màn hình xem riêng; báo cáo đang tính từ tiến độ, câu trả lời, phút học và lượt thi. Dữ liệu không cần đăng nhập, không gửi lên máy chủ và không tự đồng bộ giữa thiết bị. Người học có thể xóa dữ liệu trong **Cài đặt** hoặc chuyển dữ liệu bằng **Tải bản sao** và **Nhập bản sao**. Nhập bản sao thay thế dữ liệu trên thiết bị sau khi xác nhận.

## Phạm vi học liệu và nguồn

Khung chương được đối chiếu với `Lý thuyết/E-learning/KBGD_HP_306102.pdf` (kịch bản dạy học kết hợp, 5 trang): Chương 1 (6 tiết), Chương 2 (18 tiết), và Chương 3 (6 tiết trực tiếp + 15 tiết trực tuyến cấp độ 1). Chương 2 gồm vật chất–ý thức, phép biện chứng duy vật và lý luận nhận thức. Chương 3 còn có hình thái kinh tế–xã hội, giai cấp–dân tộc, nhà nước–cách mạng, tồn tại–ý thức xã hội và triết học về con người.

Các bài hiện là phần giải thích nhập môn do dự án biên soạn dựa theo đề cương và slide môn học; chưa thay cho giáo trình chi tiết và chưa được giảng viên duyệt. Một số chủ đề chưa được bao phủ đầy đủ. Ngân hàng có 20 câu mẫu, chia nội bộ thành nhóm Chương 1–2 và Chương 3; cách chia này không phải xác nhận phạm vi giữa kỳ/cuối kỳ. Đáp án, thuật ngữ và phạm vi thi cần được giảng viên kiểm tra trước khi dùng như ngân hàng ôn tập chính thức. Tài liệu nguồn không được phân phối trong repo này.


## Giao diện và khả năng đọc

Người học có thể chọn 5 theme, 8 kiểu chữ, 5 nền, 4 mức độ đậm và cỡ chữ từ 85% đến 160%. Một số phông phụ thuộc phông chữ có sẵn trên thiết bị; khi thiếu, trình duyệt dùng phông dự phòng.

## Kiểm thử và triển khai

Chạy `python tests/smoke.py` từ repo với Python Playwright và Chromium đã cài trên máy. Smoke test đối chiếu hai chiều danh sách event trong README với các tên event được gọi trong `app.js`, rồi kiểm tra điều hướng Back/Forward, cài đặt sau tải lại, tự kiểm tra và hoàn thành bài học, báo cáo, bắt đầu lại lượt luyện, thi thử tính giờ và xem lại, lưu góp ý cục bộ, backup/restore JSON, sự kiện cục bộ, giới hạn 500 sự kiện, viewport mobile và lỗi JavaScript trên trang. Chạy cùng kịch bản với Pages bằng `$env:HOC_TRIET_APP_URL='https://nguyenminhhieu19nht.github.io/triethocmc/'; python tests/smoke.py` trong PowerShell. Kiểm tra cú pháp bằng `node --check app.js` và `node --check ux.js`.

Ứng dụng có một bản tại thư mục gốc workspace môn học và một bản triển khai trong repo `triethocmc/`; khi sửa mã cần đồng bộ năm tệp `app.js`, `index.html`, `styles.css`, `ux.js` và `README.md`. Hai bản đều là trang tĩnh, không có Firebase hoặc chức năng đăng nhập.

### Để bật nhận góp ý trực tuyến hoặc đồng bộ Firebase

Cần một backend có thể kiểm soát quyền ghi và chống spam. Firebase cần project do chủ dự án kiểm soát, Web App config, bật Authentication (khuyến nghị đăng nhập người dùng thay vì anonymous cho dữ liệu cá nhân), Firestore database/rules và cấu hình giới hạn abuse. Rules phải chỉ cho người dùng đọc/ghi tài liệu của chính họ; feedback công khai cần endpoint/serverless function xác thực và rate limit. Web config Firebase không phải secret, nhưng service-account/private key tuyệt đối không được đưa vào website tĩnh hoặc repo. Sau khi project và quyền/rules được cung cấp, mới có thể triển khai client an toàn và xác minh bằng test; không coi việc thêm config giả là đồng bộ thật.
