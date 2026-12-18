def list_max(lst):
    if len(lst) == 1:
        return lst[0]
    rest = list_max(lst[1:])
    return lst [0] if lst[0] > rest else rest

input("Recursive max: Compares head to the max of tail. Press enter.") 
print("list_sum([1, 2, 3]):", list_max([1,2,3]))
print("list_sum([5, 10, 15]):", list_max([5, 10, 15]))
lst = [int(x) for x in input("Enter any 4 numbers separated by spaces:").split()]
input("List_max compares head to max of tail at each step. Press Enter.")
print("Maximum value:", list_max(lst))