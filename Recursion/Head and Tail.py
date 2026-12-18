input("Head-Tail: Head is the first element. Tail are all the elements after the first element. Base case is the empty list. Press enter.")
print("  [10, 20, 30] \nHead: 10 \nTail: 20, 30")
print("  [15, 20, 25] \nHead:",[15,20,25][0],"\nTail:",[15,20,25][1:])
lst = [int(x) for x in input("Enter any 3 numbers separated by spaces:").split()]
input("Head is lst[0] and Tail is lst[1:]")
print("Head:", lst[0],"\nTail:", lst[1:])