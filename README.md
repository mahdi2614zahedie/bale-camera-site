# سایت شوخی دوربینی با ارسال رضایت‌محور به ربات بله

## فایل‌ها
- `app.py`: سرور Flask و ارسال عکس به API بله
- `templates/index.html`: صفحه سایت
- `requirements.txt`: وابستگی‌ها
- `render.yaml`: تنظیمات استقرار روی Render

## آماده‌سازی ربات بله
1. در اپلیکیشن بله وارد گفت‌وگوی ربات خودت شو و `/start` بفرست.
2. شناسه گفت‌وگو (chat_id) را از آپدیت‌های ربات با ابزار/روش مورد اعتماد خودت استخراج کن. توکن را عمومی نکن.
3. در تنظیمات محیطی سرویس، `BALE_BOT_TOKEN` و `BALE_CHAT_ID` را وارد کن.

## انتشار روی Render
1. این پوشه را در یک مخزن خصوصی GitHub قرار بده.
2. در Render یک Web Service از مخزن بساز.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. دو Environment Variable بالا را اضافه کن.
6. بعد از Deploy، لینک HTTPS سرویس را باز کن. دسترسی دوربین در مرورگر به HTTPS نیاز دارد.

## اجرای آزمایشی محلی
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# متغیرهای محیطی BALE_BOT_TOKEN و BALE_CHAT_ID را تنظیم کن
python app.py
```

نکته: هر عکس فقط پس از رضایت صریح، ثبت توسط خود کاربر، پیش‌نمایش و فشردن دکمه ارسال فرستاده می‌شود. سرور عکس را روی دیسک ذخیره نمی‌کند.
