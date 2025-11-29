import requests
import json
# المفتاح الذي اعطاني اياه الموقع APILayer
api_key = "GLTEzOIFE5FgSVTQqu604tDaod31vI4R"
# بيانات التحويل
init_currency = input("Enter an inital currency: ")
target_currency = input("Enter a target currency: ")
while True :
    try:
        amount = float(input("Enter the amount: "))
    except:
        print("The amount must be a numberic value!")
        continue
    if amount == 0:
        print(" The amount must be greater than 0 ")
    else:
         break
    continue

url = (f"https://api.apilayer.com/exchangerates_data/convert?to={target_currency}&from={init_currency}&amount={str(amount)}") # رابط API مع الباراميتر المطلوبة
payload = {} # البيانات المرسلة داخل url
headers= {
  "apikey": "GLTEzOIFE5FgSVTQqu604tDaod31vI4R" # رأس الطلب لازم يحتوى على المفتاح
}
# ارسال الطلب والتحقق من نجاحه
response = requests.request("GET", url, headers=headers, data = payload)
status_code = response.status_code
if status_code  != 200 :
    print("sorry, there was problem, please try again later!")
    quit()
# تحويل الرد الى json
result = response.json()
print(result["result"])
# طباعة الرد بالكامل بشكل مرتب 
# print(json.dumps(result, indent= 4))
# عرض نتيجة التحويل
# converted_amount= (result ['result'])
# print(f"{amount}{init_currency} = {converted_amount}{target_currency}")


