def count_numbers(data):
    count=0
    for it in data:
        if isinstance(it,list):
            count+=count_numbers(it)
        elif isinstance(it,int):
            count+=1
    return count
print("count_numbers([2, [5, 7], [], [9, [1, 3]]]) =", count_numbers([2, [5, 7], [], [9, [1, 3]]]))
print("count_numbers([])=", count_numbers([]))
print("count_numbers([[], [[]]])=", count_numbers([[], [[]]]))
print("count_numbers([1, [2, [3]], 4])=", count_numbers([1, [2, [3]], 4]))