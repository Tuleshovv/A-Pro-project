email=input("введите емайл: ")
is_email=False


# for i in email:
#     if i == "@":
#         is_email=True
#         break


#     if is_email:
#         print("Это емайл")
#     else:
#         print("Это не емайл")

if "@" in email:
    print("это емайл")
else:
    print("это не емайл")
