stack = []
poped = []

n = 10

for i in range(n):
    inp = input("stack push : ")
    stack.append(inp)

print("Stack now : ", stack)

for i in range(n): 
    x = stack.pop()
    poped.append(x)
    print(" Popped : ", x)

print("poped now : ", poped)