def find_position(ls,k):
    for i in range(len(ls)):
        if ls[i] == k:
            return i
    return -1

my_list = [5,10,15,20,25]
result = find_position(my_list,15)
print(result)