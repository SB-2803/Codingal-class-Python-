def list_sum(lst):
    if lst == []:
        return 0
    return lst[0] + list_sum(lst[1:])

input("Recursive sum: Adds head to the sum of tail until empty. Press enter.") 
print("list_sum([1, 2, 3]):", list_sum([1,2,3]))
print("list_sum([5, 10, 15]):", list_sum([5, 10, 15]))
lst = [int(x) for x in input("Enter any 4 numbers separated by spaces:").split()]
input("List_sum adds head to list_sum(tail) until the list is empty. Press Enter.")
print("Sum:", list_sum(lst))