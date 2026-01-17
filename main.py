import os
import re
from telethon import TelegramClient, sync, events
from telethon.sessions import StringSession

# دریافت اطلاعات از متغیرهای محیطی گیت‌هاب
api_id = int(os.environ['API_ID'])
api_hash = os.environ['API_HASH']
session_string = os.environ['SESSION_STRING']

target_channels = ['v2ray_configs_pool', 'V2rayNGn', 'v2rayng_org'] # کانال‌های دلخواه
limit_msg = 50 
output_file = 'subscribed_configs.txt'

client = TelegramClient(StringSession(session_string), api_id, api_hash)

async def main():
    print("--- شروع استخراج کانفیگ‌ها ---")
    all_configs = []
    regex_pattern = r'(vless|vmess|trojan|ss)://.*?(?=\s|$)'

    for channel in target_channels:
        try:
            print(f"Checking {channel}...")
            channel_entity = await client.get_entity(channel)
            async for message in client.iter_messages(channel_entity, limit=limit_msg):
                if message.text:
                    configs = re.findall(regex_pattern, message.text)
                    for conf in configs:
                        clean_conf = conf.strip()
                        if clean_conf not in all_configs:
                            all_configs.append(clean_conf)
        except Exception as e:
            print(f"Error checking {channel}: {e}")

    # خواندن کانفیگ‌های قدیمی (برای اینکه اگر کانال جدیدی چیزی نداشت، قبلی‌ها پاک نشن)
    if os.path.exists(output_file):
        with open(output_file, 'r', encoding='utf-8') as f:
            old_configs = [line.strip() for line in f if line.strip()]
            # اضافه کردن قدیمی‌ها به لیست جدید اگر تکراری نباشند
            for old in old_configs:
                if old not in all_configs:
                    all_configs.append(old)

    # ذخیره نهایی
    with open(output_file, 'w', encoding='utf-8') as f:
        for conf in all_configs:
            f.write(conf + '\n')
    print(f"Total configs saved: {len(all_configs)}")

with client:
    client.loop.run_until_complete(main())