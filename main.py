import json
import requests
import string

# 1-misol

# try:
#     a=int(input("Son kiriting --> "))
#     print(f"Siz kiritgan son : {a}")
# except ValueError:
#     print("Faqat son kiriting !")

# 2-misol

# try:
#     a=int(input(" a ga son kiriting --> "))
#     b=int(input("b ga son kiriting --> "))

#     result=a/b
#     print(result)
# except ZeroDivisionError:
#     print("Sonni 0 ga bo'lib bo'lmaydi !")
# except ValueError:
#     print("Faqat son kiriting !")

# # 3-misol

# try:
#     fruits = ["apple", "banana", "orange", "kiwi"]

#     indx=int(input("Index raqamini kiriting --> "))
#     print(fruits[indx])
# except IndexError:
#     print("Bunday index mavjud emas !")

# 4-misol

# def check_age(age):
#     try:
#         age=int(age)
#         if 7<=age<=100:
#             return True
#         else:
#             return False


#     except ValueError:
#         return False

# print(check_age("13"))
# print(check_age("salom"))
# print(check_age("1002"))
# print(check_age("-2"))

# 5-misol

# try:
#     file=open('message.txt',mode='r',encoding='utf-8')
#     context=file.read()
#     print(context)
# except FileNotFoundError:
#     print("Fayl topilmadi !")

# 6-misol
 
# try:
#     student = {
#     "name": "Ali",
#     "age": 20,
#     "course": "Python"
#     }

#     ky=input("Key kiriting --> ").lower()
#     print(student[ky])
# except KeyError:
#     print("Bunday ma'lumot mavjud emas !")

# 7-misol

# products = [
# {"name": "Laptop", "price": 1200},
# {"name": "Mouse", "price": 25},
# {"name": "Keyboard", "price": 70}
# ]

# file=open('products.json', mode='w', encoding="utf-8")
# json.dump(products,file, indent=4)
# for i in products:
#     print(i["name"])

# 8-misol

# def validate_name(name):
#     if len(name)>3:
#         return True
#     else:
#         return False

# def validate_email(email):
#     if '@' in email and '.' in email and email[0] !="@" and email[-1] !='@':
#         return True
#     else: 
#         return False

# def validate_age(age):
#     try:
#         if 16 < int(age) < 60:
#             return True
#         else:
#             return False
#     except ValueError:
#         return False

# file=open('users.txt', mode="r", encoding='utf-8')
# valid=open('valid_users.txt', mode='w', encoding='utf-8')
# invalid=open('invalid_users.txt', mode='w', encoding='utf-8')

# for line in file:
#     if len(line.split(" ")) !=3:
#         invalid.write(line)
#     else:
#         lst=line.split(' ')
#         name=validate_name(lst[0])
#         email=validate_email(lst[1])
#         age=validate_age(lst[2])

#         if name and email and age:
#             valid.write(line)
#         else:
#             invalid.write(line)
# file.close()
# valid.close()
# invalid.close()

# 9-misol

# try:
#     url=requests.get("https://restcountries.com/v3.1/all")
#     sayt=url.json()

#     json_data=[]

#     for i in sayt:
#         davlat=i['country']
#         poytaxt=i['capital']
#         populatsiya=i['population']
#         region=i['region']

#         json_data.append({
#             "Davlat" : davlat,
#             "Poytaxt" : poytaxt,
#             "Populatsiya" : populatsiya,
#             "Region" : region
#         })

#     file=open("countries.json", mode='w', encoding='utf-8')
#     json.dump(json_data,file,indent=4)
#     file.close()
# except requests.exceptions.RequestException as e:
#     print("API bilan bog'lanishdagi xatolik !",e)

#  10-misol

# def validate_name(name):
#     if name.isalpha() and len(name) >= 3:
#         return True
#     else: 
#         return False

# def validate_email(email):
#     if '@' in email and "." in email and ' ' not in email:
#         return True
#     else:
#         return False

# def validate_age(age):
#     if age.isdigit() and 18 <= int(age) <= 65:
#         return True
#     else:
#         return False

# def validate_password(password):
#     if len(password) >= 8 and any(i.isdigit() for i in password) and any(i.isalpha() for i in password):
#         return True
#     else:
#         return False

# json_data=[]
# error_data=[]

# try:
#     file=open('register.txt', mode='r', encoding='utf-8')


#     registered=open('registered.json', mode='w', encoding='utf-8')
#     errors=open('errors.json', mode='w', encoding='utf-8')

#     for line in file:
#         data=line.split(" ")
#         ism=data[0]
#         email=data[1]
#         yosh=data[2]
#         parol=data[3].strip()

#         if not validate_name(ism):
#             error_data.append({
#                 "user": ism,
#                 'error' : "Ism notog'ri"
#             })

#         elif not validate_email(email):
#             error_data.append({
#                 "user": ism,
#                 'error' : "Emailingizda @ yoki . mavjud emas"
#             })
#         elif not validate_age(yosh):
#             error_data.append({
#                 "user": ism,
#                 'error' : "Yoshingiz tog'ri kelmadi"
#             })
#         elif not validate_password(parol):
#             if len(parol) <= 8:
#                     sabab = "Password juda qisqa"
#             elif not any(i.isdigit() for i in parol):
#                     sabab = "Passwordda raqam yo'q"
#             else:
#                     sabab = "Passwordda harf yo'q"

#             error_data.append({
#                     "user": ism,
#                     "error": sabab
#                 })
#         else:
#             json_data.append({
#                 "name" : ism,
#                 "email" : email,
#                 "age" : yosh,
#                 "password" : parol
#             })

#     json.dump(json_data,registered,indent=4)
#     json.dump(error_data,errors,indent=4)

#     file.close()
#     registered.close()
#     errors.close()

# except FileNotFoundError:
#     print("Bunday file topilmadi !")

#11-misol

url=requests.get("https://cbu.uz/uz/arkhiv-kursov-valyut/json/")
money=url.json()

json_data=[]

for mon in money:
    tur=mon["Ccy"]
    nominal=mon["Nominal"]
    qiymat=mon["Rate"]
    vaqt=mon["Date"]
    json_data.append({
        "currency" : tur,
        "nominal" : nominal,
        "amount" : qiymat,
        "vaqt" : vaqt
    })

file=open("money.json", mode='w', encoding='utf-8')
json.dump(json_data,file, indent=5)
file.close()