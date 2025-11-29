# #(______ الاستعداد للتعامل مع الموقع (API))
# ###   نستورد من المكتبة حتى نقدرنرسل طلبات (http requests) الى الانترنت
# import requests

# ###  ونضع المفتاح الخاص بناendpointنجهز رابط تحويل العملات

# # API endpoint for currency conversion
# endpoint = "https://api.apilayer.com/exchangerates_data/convert"
# # API key
# api_key = "GLTEzOIFE5FgSVTQqu604tDaod31vI4R"
# #(__جلب جميع العملات الممكنة)
# ###   يحوى كل عملةdictionaryوهو عبارة عن قاموس ['symbols']لجلب كل رموز العملات مع اسمائهم ثم نأخذ من الرد جزء  symbols نرسل طلب الى رابط
# # Get list of available currencies
# currencies_response = requests.get(
#     "https://api.apilayer.com/exchangerates_data/symbols",
#     headers={"apikey": api_key}
# )
# currencies = currencies_response.json()['symbols']
# ### تمر على قاموس العملات وترجع قائمة تحتوى فقط على الرمز والاسم لكل عملةforعرض جميع العملات المتاحة والحلقة 
# # List all available currencies
# print("Available currencies:")
# for code, name in currencies.items():
#     print(f"{code} - {name}")

# #(_____طلب بيانات التحويل من المستخدم ()
# ### طلب العملة الاولى (من) 
# # Get input from the user for the from and to currencies and the amount
# while True:
#     from_currency = input("\nEnter the 'from' currency code: ").upper()
#     if from_currency not in currencies:
#         print("Invalid currency code. Please try again.")
#     else:
#         break
# ###  طلب العملة الثانية (الى)

# while True:
#     to_currency = input("Enter the 'to' currency code: ").upper()
#     if to_currency not in currencies:
#         print("Invalid currency code. Please try again.")
#     else:
#         break
# ### طلب المبلغ
# while True:
#     try:
#         amount = float(input("Enter the amount: "))
#         if amount <= 0:
#             print("Amount must be greater than zero. Please try again.")
#         else:
#             break
#     except ValueError:
#         print("Invalid amount. Please enter a number.")
# #(___ تنفيذ عملية التحويل)
# ### نجهز البيانات التي نرسلها الى الموقع
# # Perform the conversion
# params = {
#     "from": from_currency,
#     "to": to_currency,
#     "amount": amount
# }
# ###data ونخزنه في  json()نرسل معه المعطيات الباراميترز  ,نرسل معه المفتاح في الهيدر نأخذ الرد ونحوله صيغة  endpoint نرسل طلب الى رابط التحويل 
# response = requests.get(endpoint, params=params, headers={"apikey": api_key})
# data = response.json()
# # (____عرض نتيجة التحويل للمستخدم)
# # Show the result
# ### اذا الرد رجع بشكل ناجح وكان النتيجة موجودة في البيانات ناخذ النتيجة ونطبعها اذا كان هناك خطأ نطبع له الخطأ
# if response.status_code == 200 and 'result' in data:
#     converted_amount = data['result']
#     print(f"\n{amount} {from_currency} = {converted_amount:.2f} {to_currency}")
# else:
#     print("An error occurred during the conversion.")


