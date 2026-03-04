# Telegram Message Auditor

## 🚀 Workflow
1. Khởi động Client Telegram (Telethon).
2. Thu thập danh sách ID và Khung thời gian từ người dùng.
3. Duyệt qua tất cả hội thoại (Dialogs) dạng Group/Channel.
4. Lọc tin nhắn của người gửi có ID nằm trong danh sách.
5. Chỉ đếm tin nhắn nằm trong phạm vi `start_datetime` và `end_datetime`.
6. Xuất thống kê ra Terminal.

## 🛠 Tools Used
- `Python` + `Telethon`

## ⚠️ Error Handling
- Nếu ID không hợp lệ: Bỏ qua.
- Nếu ngày giờ sai định dạng: Yêu cầu nhập lại.
- Nếu bị Flood Wait: Tự động chờ theo cơ chế của Telethon.
