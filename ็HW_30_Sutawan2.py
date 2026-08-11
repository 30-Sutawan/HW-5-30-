def sum_squares(numbers):
    total = 0
    for x in numbers:
        total += x**2
    return total
my_list = [50,500,5000]
result = sum_squares(my_list)
print(result)