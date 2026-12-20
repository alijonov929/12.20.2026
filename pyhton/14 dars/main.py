# son = int(input("Raqam kiriting: "))
# while son > 0:
#     print(son)
#     son -= 1
# print("0")


# togri_parol = "najot talim"
# while True:
#     parol = input("Parol kiriting: ")
#     if parol == togri_parol:
#         print("Tizimga kirdingiz")
#         break


import random

ball = 0

while ball < 10:
    a = random.randint(1, 20)
    b = random.randint(1, 20)
    togri_javob = a + b

    javob = int(input(f"{a} + {b} = ? Javobni kiriting: "))

    if javob == togri_javob:
        ball += 1
        print(f"Togri! Hozirgi ball: {ball}")
    else:
        ball -= 1
        print(f"Notogri! Togri javob {togri_javob} edi. Hozirgi ball: {ball}")

print("Siz yutdingiz")

