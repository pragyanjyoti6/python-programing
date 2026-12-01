"""
Problem: The Shopping Check

Write a program that:

Asks the user for the price of one item
Asks how many items they want to buy
Asks how much money they have
Prints the total cost
Prints how much money they'd have left over (this can be negative)
Prints True or False for whether they can afford it
"""
a = int(input("price of one item = "))
b = int(input("items want to buy = "))
c = int(input("money you have = "))
d = a * b
print("total cost = " + str(d))
e = c - d
print("remaining money = " + str(e))
print("affordable = " + str(c >= d))