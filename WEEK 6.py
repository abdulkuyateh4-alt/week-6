firstname = input("please enter your name: ")
second_name = input("please enter your name: ")
spouse_name = firstname + " " + second_name
age = int(input("please enter your age: "))
description =  input("please enter your description: ")

# a basic calculator
TEST1=float(input(" enter TEST 1: "))
TEST2=float(input(" enter TEST 2: "))
TEST3=float(input(" enter TEST 3: "))
TEST4=float(input(" enter TEST 4: "))
TEST5=float(input(" enter TEST 5: "))
TEST6=float(input(" enter TEST 6: "))

# CALCULATING THE AVERAGE
average=float(TEST1+TEST2+TEST3+TEST4+TEST5+TEST6)/6
if average >= 90:
    print("A")
elif average >= 80:
    print("B")
elif average >= 70:
    print("C")
elif average >= 60:
    print("D")
else:
    print("u fail baim baim")

print("my first name is" , firstname)
print("my second name is" , second_name)
print("my spouse name is", spouse_name)
print("my age is")
print("my description", description )
print ("average>=90")





