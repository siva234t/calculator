NUM1 = int(input("put thy number:"))
operator =  input("enter thy operator e.g ADD,SUB,MUT:")
NUM2 = int(input("put a second number:"))


if operator == "+" :
    print(NUM1 + NUM2)
elif operator == "-":
    print(NUM2-NUM1)
elif operator == "*" :
    print(NUM1*NUM2)
else:
    print("SyntaxError")