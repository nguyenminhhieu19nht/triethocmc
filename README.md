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

Các bài hiện là phần giải thích nhập môn do dự án biên soạn dựa theo đề cương và slide môn học; chưa thay cho giáo trình chi tiết và chưa được giảng viên duyệt. Site có 20 bài/20 câu mẫu, nhưng không đại diện toàn bộ học phần. Một số phần còn sơ lược: tiến trình phát triển triết học Mác–Lênin; ba hình thức và đầy đủ vai trò của thực tiễn cùng các tính chất chân lý; nguồn gốc/kiểu/hình thức nhà nước và quan hệ giai cấp–dân tộc–nhân loại; quan hệ cá nhân–xã hội và vấn đề con người ở Việt Nam. Các mục cần trích định nghĩa từ giáo trình được chỉ định, nhất là định nghĩa quần chúng nhân dân, cần hoàn thiện sau khi có đúng giáo trình. Ngân hàng có 20 câu mẫu, chia nội bộ thành nhóm Chương 1–2 và Chương 3; cách chia này không phải xác nhận phạm vi giữa kỳ/cuối kỳ. Đáp án, thuật ngữ và phạm vi thi cần được giảng viên kiểm tra trước khi dùng như ngân hàng ôn tập chính thức. Tài liệu nguồn không được phân phối trong repo này.


## Giao diện và khả năng đọc

Người học có thể chọn 5 theme, 8 kiểu chữ, 5 nền, 4 mức độ đậm và cỡ chữ từ 85% đến 160%. Một số phông phụ thuộc phông chữ có sẵn trên thiết bị; khi thiếu, trình duyệt dùng phông dự phòng.

## Kiểm thử và triển khai

Chạy `python tests/smoke.py` từ repo với Python Playwright và Chromium đã cài trên máy. Ngoài smoke tương tác, test kiểm tra 20 bài/20 câu, ID duy nhất, ánh xạ bài vào chương và chỉ số đáp án hợp lệ. Test cũng đối chiếu hai chiều danh sách event trong README với các tên event được gọi trong `app.js`, rồi kiểm tra điều hướng Back/Forward, cài đặt sau tải lại, tự kiểm tra và hoàn thành bài học, báo cáo, bắt đầu lại lượt luyện, thi thử tính giờ và xem lại, lưu góp ý cục bộ, backup/restore JSON, sự kiện cục bộ, giới hạn 500 sự kiện, viewport mobile và lỗi JavaScript trên trang. Chạy cùng kịch bản với Pages bằng `$env:HOC_TRIET_APP_URL='https://nguyenminhhieu19nht.github.io/triethocmc/'; python tests/smoke.py` trong PowerShell. Kiểm tra cú pháp bằng `node --check app.js` và `node --check ux.js`.

Ứng dụng có một bản tại thư mục gốc workspace môn học và một bản triển khai trong repo `triethocmc/`; khi sửa mã cần đồng bộ năm tệp `app.js`, `index.html`, `styles.css`, `ux.js` và `README.md`. Hai bản đều là trang tĩnh, không có Firebase hoặc chức năng đăng nhập.

### Để bật nhận góp ý trực tuyến hoặc đồng bộ Firebase

Cần backend có thể kiểm soát quyền ghi và chống spam. Trạng thái repo hiện tại: website chỉ có HTML/CSS/JavaScript tĩnh, code góp ý chỉ thêm vào `state.feedback` rồi lưu `localStorage`, không có `fetch`/API gửi dữ liệu, Firebase SDK/config, Auth hay Firestore Rules. GitHub Pages không chạy endpoint server-side.

Checklist để triển khai:

- **Firebase sync:** chủ dự án tạo/cấp Firebase project và Web App config công khai; bật Authentication và Firestore; quyết định chính sách tài khoản/khôi phục; cung cấp schema cùng Firestore Rules đã deploy và kiểm tra quyền mỗi người dùng chỉ đọc/ghi dữ liệu của chính họ. Web config Firebase không phải secret; service-account/private key không được đưa vào repo hoặc website.
- **Góp ý online:** chọn endpoint serverless/backend do chủ dự án kiểm soát; định nghĩa payload, xác thực/giới hạn tần suất/chống spam, cách xử lý dữ liệu cá nhân và nơi người soạn tiếp nhận; cấp URL môi trường phù hợp để kiểm thử. Chỉ đổi nhãn “lưu” thành “gửi” sau khi request thật được xác minh đầu-cuối.
- **Compiler an toàn:** chọn dịch vụ thực thi mã riêng có sandbox cô lập, giới hạn CPU/bộ nhớ/thời gian/kích thước, không có quyền mạng hoặc bí mật, dọn môi trường sau lượt chạy; xác định ngôn ngữ/API, endpoint và chính sách abuse. Không thực thi mã người dùng trong trang GitHub Pages.

Khi có các tài nguyên/quyết định trên, mới tích hợp và kiểm thử end-to-end. Không dùng config giả để mô phỏng backend thật.
