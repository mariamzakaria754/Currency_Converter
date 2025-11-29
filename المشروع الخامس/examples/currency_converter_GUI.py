import requests
import json

# المفتاح الذي أعطاني إياه الموقع APILayer
api_key = "GLTEzOIFE5FgSVTQqu604tDaod31vI4R"

# بيانات التحويل
init_currency = input("Enter an initial currency: ")  # إدخال العملة الأصلية (مثلاً: USD)
target_currency = input("Enter a target currency: ")  # إدخال العملة الهدف (مثلاً: EUR)

# التحقق من المبلغ المدخل
while True:
    try:
        amount = float(input("Enter the amount: "))  # تحويل المبلغ إلى رقم عشري
    except:
        print("The amount must be a numeric value!")  # رسالة خطأ إذا لم يكن المبلغ رقمًا
        continue
    if amount == 0:
        print("The amount must be greater than 0")  # رفض الصفر
    else:
        break  # الخروج من الحلقة إذا كان الإدخال صحيحًا

# تكوين رابط API مع القيم المطلوبة
url = (
    f"https://api.apilayer.com/exchangerates_data/convert"
    f"?to={target_currency}&from={init_currency}&amount={amount}"
)

payload = {}  # لا نرسل بيانات في الجسم، فقط في الرابط

# رأس الطلب يحتوي على مفتاح API
headers = {
    "apikey": api_key
}

# إرسال الطلب
response = requests.request("GET", url, headers=headers, data=payload)
status_code = response.status_code

# التحقق من نجاح الاستجابة
if status_code != 200:
    print("Sorry, there was a problem, please try again later!")
    quit()

# تحويل الرد إلى JSON
result = response.json()

# استخراج القيمة المحوّلة
converted_amount = result["result"]

# طباعة النتيجة
print(f"{amount} {init_currency} = {round(converted_amount, 2)} {target_currency}")


#  نسخة البرنامج مع واجهة رسومية (GUI) باستخدام Tkinter:
# إنشاء النافذة
import tkinter as tk
from tkinter import messagebox
import requests

# دالة التحويل التي تتصل بخدمة تحويل العملات عبر الإنترنت
def convert_currency():
    from_currency = entry_from.get().upper()  # الحصول على العملة الأصلية وتحويلها لأحرف كبيرة
    to_currency = entry_to.get().upper()      # الحصول على العملة الهدف وتحويلها لأحرف كبيرة
    
    try:
        amount = float(entry_amount.get())    # محاولة تحويل المبلغ إلى رقم عشري
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")  # رسالة خطأ في حال كان الإدخال غير رقمي
        return

    # إنشاء رابط API باستخدام العملات المدخلة والمبلغ
    url = f"https://api.apilayer.com/exchangerates_data/convert?to={to_currency}&from={from_currency}&amount={amount}"
    headers = {"apikey": "GLTEzOIFE5FgSVTQqu604tDaod31vI4R"}  # رأس الطلب يحتوي على مفتاح API
    
    response = requests.get(url, headers=headers)  # إرسال الطلب
    if response.status_code != 200:  # التحقق من نجاح الطلب
        messagebox.showerror("Error", "An error occurred while contacting the service.")
        return

    data = response.json()  # تحويل الرد إلى صيغة JSON
    result = data.get("result")  # استخراج نتيجة التحويل

    if result:
        # عرض النتيجة في التسمية إذا تم العثور على نتيجة
        label_result.config(text=f"{amount} {from_currency} = {round(result, 2)} {to_currency}")
    else:
        # رسالة خطأ إذا كانت رموز العملات غير صحيحة
        messagebox.showerror("Error", "Please check the currency codes.")

# ===== واجهة المستخدم =====

window = tk.Tk()  # إنشاء نافذة رئيسية
window.title("Currency Converter")  # تعيين عنوان النافذة
window.geometry("400x250")  # تحديد حجم النافذة

# العنوان العلوي للواجهة
tk.Label(window, text="Currency Converter", font=("Helvetica", 18))\
    .grid(row=0, column=0, columnspan=2, pady=10)

# حقل إدخال العملة الأصلية
tk.Label(window, text="From Currency:", font=("Helvetica", 12))\
    .grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_from = tk.Entry(window, font=("Helvetica", 12))
entry_from.grid(row=1, column=1, padx=5, pady=5)

# حقل إدخال العملة الهدف
tk.Label(window, text="To Currency:", font=("Helvetica", 12))\
    .grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_to = tk.Entry(window, font=("Helvetica", 12))
entry_to.grid(row=2, column=1, padx=5, pady=5)

# حقل إدخال المبلغ
tk.Label(window, text="Amount:", font=("Helvetica", 12))\
    .grid(row=3, column=0, sticky="e", padx=5, pady=5)
entry_amount = tk.Entry(window, font=("Helvetica", 12))
entry_amount.grid(row=3, column=1, padx=5, pady=5)

# زر التحويل المرتبط بالدالة convert_currency
btn_convert = tk.Button(window, text="Convert", font=("Helvetica", 12),
                        bg="#4a7bd3", fg="white", command=convert_currency)
btn_convert.grid(row=4, column=0, columnspan=2, pady=10)

# تسمية لعرض نتيجة التحويل
label_result = tk.Label(window, text="", font=("Helvetica", 14), fg="#333")
label_result.grid(row=5, column=0, columnspan=2, pady=10)

# تشغيل الحلقة الرئيسية للواجهة
window.mainloop()



