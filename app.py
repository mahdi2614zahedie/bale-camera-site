import os
import requests
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024  # 8 MB total request

BOT_TOKEN = os.environ.get("BALE_BOT_TOKEN", "").strip()
ADMIN_CHAT_ID = os.environ.get("BALE_CHAT_ID", "").strip()
BALE_API = f"https://tapi.bale.ai/bot{BOT_TOKEN}"

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/send")
def send_photo():
    # User must explicitly confirm consent and press the send button.
    if request.form.get("consent") != "yes":
        return jsonify(ok=False, error="ابتدا رضایت خود را تأیید کنید."), 400

    photo = request.files.get("photo")
    if not photo or not photo.filename:
        return jsonify(ok=False, error="عکسی انتخاب نشده است."), 400

    if not BOT_TOKEN or not ADMIN_CHAT_ID:
        return jsonify(ok=False, error="تنظیمات سرور کامل نیست."), 500

    if photo.mimetype not in ("image/jpeg", "image/png", "image/webp"):
        return jsonify(ok=False, error="فقط فایل تصویری معتبر مجاز است."), 415

    try:
        # Send directly to Bale; the server does not save the image.
        files = {"photo": (secure_filename(photo.filename) or "photo.jpg",
                           photo.stream, photo.mimetype)}
        data = {"chat_id": ADMIN_CHAT_ID,
                "caption": "عکس با رضایت کاربر از سایت ارسال شد."}
        response = requests.post(
            f"{BALE_API}/sendPhoto", data=data, files=files, timeout=30
        )
        result = response.json()
        if response.ok and result.get("ok"):
            return jsonify(ok=True, message="عکس با موفقیت ارسال شد.")
        app.logger.warning("Bale API error: %s", result)
        return jsonify(ok=False, error="ارسال به بله ناموفق بود؛ تنظیمات ربات را بررسی کن."), 502
    except requests.RequestException:
        app.logger.exception("Bale connection failed")
        return jsonify(ok=False, error="ارتباط با بله برقرار نشد؛ دوباره تلاش کن."), 502

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
