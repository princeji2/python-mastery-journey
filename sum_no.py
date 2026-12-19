target = int(input("Enter the target number: "))
even_numbers = 0
for number in range(2, target + 1, 2):
    even_numbers += number
print(even_numbers)