import requests
import smtplib

URL = "https://reservation.frontdesksuite.com/wuppertal/kfz/ReserveTime/TimeSelection?pageId=f009db06-d107-43f6-a68a-2dafead684e2&buttonId=fca8673f-d78b-4e3a-b6f2-9a36c607c254&culture=de"

EMAIL = "ibrahim.wanes@gmail.com"
APP_PASSWORD = "حط_كلمة_تطبيق_جيميل"

def send_email():
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL, APP_PASSWORD)

    subject = "🚗 موعد متاح!"
    body = "في موعد جديد! ادخل بسرعة: " + URL

    msg = f"Subject: {subject}\n\n{body}"

    server.sendmail(EMAIL, EMAIL, msg)
    server.quit()

def check():
    r = requests.get(URL)
    text = r.text.lower()

    if "keine termine" not in text:
        send_email()

check()
