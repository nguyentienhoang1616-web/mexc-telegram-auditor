import os
import asyncio
import re
from datetime import datetime, timedelta, timezone
try:
    from telethon import TelegramClient, events
except ImportError:
    print("-> Đang cài đặt thư viện Telethon...")
    os.system("pip install telethon")
    from telethon import TelegramClient, events

# Configuration (Để trong .env hoặc nhập tay)
API_ID = os.getenv("TELEGRAM_API_ID")
API_HASH = os.getenv("TELEGRAM_API_HASH")

async def audit_messages():
    print("==========================================")
    print("   TELEGRAM MESSAGE AUDITOR - PRO")
    print("==========================================")
    
    global API_ID, API_HASH
    if not API_ID or not API_HASH:
        print("[!] Thiếu API_ID hoặc API_HASH.")
        API_ID = input("Nhập API_ID (lấy từ my.telegram.org): ")
        API_HASH = input("Nhập API_HASH: ")
        if not API_ID or not API_HASH: return

    client = TelegramClient('session_name', int(API_ID), API_HASH)
    
    # Bổ sung hướng dẫn nhập số điện thoại rõ ràng hơn
    print("\n[ĐĂNG NHẬP] Nếu đây là lần đầu, bạn cần nhập số điện thoại.")
    print("Vui lòng nhập định dạng quốc tế, ví dụ: +84912345678")
    
    try:
        await client.start()
    except Exception as e:
        if "phone number is invalid" in str(e).lower():
            print("\n[LOI] Số điện thoại không hợp lệ!")
            print("Gợi ý: Phải có dấu + và mã quốc gia (ví dụ +84 cho Việt Nam).")
        else:
            print(f"\n[LOI] Không thể đăng nhập: {e}")
        return

    print("\n[BƯỚC 1] NHẬP THÔNG TIN ACCOUNT")
    print("Gợi ý: Nhập ID (số) hoặc Username (ví dụ: @Claudia_MEXC), cách nhau bởi dấu phẩy.")
    ids_raw = input("Nhập danh sách Account: ")
    
    # Chuẩn hóa danh sách đích: bỏ @, chuyển về chữ thường để so sánh
    target_list = []
    for i in ids_raw.split(","):
        clean = i.strip().lower()
        if clean.startswith("@"): clean = clean[1:]
        if clean: target_list.append(clean)

    print("\n[BƯỚC 2] NHẬP KHUNG THỜI GIAN")
    start_date_str = input("Ngày bắt đầu (DD/MM/YYYY): ")
    start_hour = int(input("Giờ bắt đầu (0-23): "))
    
    end_date_str = input("Ngày kết thúc (DD/MM/YYYY): ")
    end_hour = int(input("Giờ kết thúc (0-23): "))

    try:
        # Sử dụng UTC để so sánh chính xác với Telegram (Telethon dùng UTC cho message.date)
        # Giả định người dùng nhập giờ VN (UTC+7), ta chuyển về UTC
        tz_offset = 7
        start_dt = datetime.strptime(start_date_str, "%d/%m/%Y").replace(hour=start_hour, minute=0, second=0, tzinfo=timezone.utc) - timedelta(hours=tz_offset)
        end_dt = datetime.strptime(end_date_str, "%d/%m/%Y").replace(hour=end_hour, minute=0, second=0, tzinfo=timezone.utc) - timedelta(hours=tz_offset)
    except Exception as e:
        print(f"[LOI] Định dạng ngày giờ không đúng: {e}")
        return

    print(f"\n-> Đang rà soát (Giờ VN): {start_date_str} {start_hour}h đến {end_date_str} {end_hour}h...")
    print("-" * 50)

    # Dictionary lưu kết quả
    results = {t: 0 for t in target_list}

    async for dialog in client.iter_dialogs():
        if not dialog.is_group and not dialog.is_channel:
            continue
            
        print(f"[*] Đang kiểm tra: {dialog.name}...", end="\r")
        
        async for message in client.iter_messages(dialog.id, limit=2000, offset_date=end_dt + timedelta(hours=1)):
            # Tin nhắn Telethon trả về là UTC
            if message.date < start_dt:
                break
            if message.date > end_dt:
                continue
                
            # Kiểm tra ID hoặc Username
            sender = await message.get_sender()
            if not sender: continue
            
            sender_id = str(sender.id)
            sender_user = (sender.username or "").lower()
            
            if sender_id in target_list or sender_user in target_list:
                # Tìm key chính xác trong results để cộng vào
                key = sender_id if sender_id in target_list else sender_user
                results[key] += 1

    print("\n" + "="*40)
    print(f"KẾT QUẢ RÀ SOÁT TIN NHẮN")
    print(f"Khung giờ (VN): {start_date_str} {start_hour}h -> {end_date_str} {end_hour}h")
    print("="*40)
    for target in target_list:
        count = results.get(target, 0)
        print(f"Account {target}: {count} tin nhắn")
    print("="*40)
    
    await client.disconnect()

if __name__ == "__main__":
    asyncio.run(audit_messages())
