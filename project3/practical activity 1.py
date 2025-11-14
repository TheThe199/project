name = input("what is your name")
age = int(input("enter your age:"))

# Loops (Repitation)
for i in range(3): # for every entiger between one and three (in the range between one and three)
    print("Linhle")
if age >=18: # if age is greater or equal to 18 print the statement below
        print(f"Hello {name} you are able to vote")
elif age >18 : #or if age is greater than 18
        print(f"Hello {name} you are a teenager")
else: # or else print the statement below
        print(f"Hello{name} you are unable to vote")
    

