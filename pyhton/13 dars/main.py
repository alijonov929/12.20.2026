students = ["Nabijon","Mehriddin","Umar","Abdulloh","Abdulloh Kadirov"]
for student in students:
    print(student)


brend = ["Nike","Adidas","Puma",]
for brendlar in brend:
    print(brendlar)


for i in range(5):
    print(i)

    for i in range(5, 10):
        print(i)

        for i in range(5,20,2):
            print(i)

for i in range(50,101,2):
        print(i)

        
        sonlar = [12,5,18,47,62]
        for son in sonlar:
            print(son)


numbers = [1,2,3,4,5,6,7,8,9,10]
for number in numbers:
    if number % 2 == 0:
        print(f"{number} juft son")
    else:
        print(f"{number} toq son")

yoshlar =[12,8,9,11,15,10,13,12,14,9,11,8]
if yoshlar:
        for yosh in yoshlar:
            if yosh < 12:
                print(f"{yosh} Kids")
            elif yosh < 15:
                print(f"{yosh} Teens")   
