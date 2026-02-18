print("Welcome to the main program!")

start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))

even = []
odd = []
while start <= end:
    squares = start ** 2
    if squares % 2 == 0:
        even.append(squares)
    else:
        odd.append(squares)

    start += 1
    
print("Even squares:", even)
print("Odd squares:", odd)