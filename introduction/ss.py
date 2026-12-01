a = int(input("price of one item = "))
b = int(input("items want to buy = "))
c = int(input("money you have = "))
d = a * b
print("total cost = " + str(d))
e = c - d
print("remaining money = " + str(e))
print("affordable = " + str(c >= d))