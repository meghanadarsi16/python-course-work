numbers = [1,2,3,4,5]
squares = []

for n in numbers:
    squares.append(n*n)
print(squares)

#using list comprehension
numbers = [1,2,3,4,5]
squares = [n * n for n in numbers]
print(squares)