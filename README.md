# Telegram Message Auditor

Skill giúp rà soát số lượng tin nhắn của các Account cụ thể trong một khung thời gian trên Telegram.

## 🛠 Cách lấy API ID và API Hash (Chỉ làm 1 lần)
1. Truy cập [my.telegram.org](https://my.telegram.org).
2. Đăng nhập bằng số điện thoại của bạn.
3. Chọn **API development tools**.
4. Tạo một ứng dụng mới (Tên gì cũng được).
5. Copy `App api_id` và `App api_hash` để dán vào tool khi được hỏi.

## 🚀 Cách sử dụng Standalone (Dành cho người không dùng Antigravity)
1. Tải thư mục `telegram-message-auditor`.
2. Chạy file `run_tele_audit.bat`.
3. Nhập API ID, API Hash.
4. Nhập danh sách ID tài khoản cần rà soát.
5. Nhập khung thời gian (Ngày, Giờ).
6. Đợi tool quét qua các nhóm mà tài khoản của bạn đang tham gia.

## 💡 Lưu ý
- Tool sẽ quét tất cả các Nhóm (Groups) mà tài khoản của bạn đang có mặt.
- Lần đầu chạy sẽ yêu cầu nhập Số điện thoại và Mã xác nhận gửi về Telegram của bạn.
