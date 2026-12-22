def count_parantheses(n, l=0, r=0):
    if l == n and r == n:
        return 1
    total = 0
    if l > r:
        total += count_parantheses(n, l, r+1)
    if l < n:
        total += count_parantheses(n, l+1, r)
    return total

input("It counts every valid {} sequence and returns 1 at each valid step. Press Enter")
print(" count_parentheses(3):", count_parantheses(3))
print(" count_parentheses(4):", count_parantheses(4))
n = int(input("Enter n:"))
input("l>r closes l<n opens, and adds 1 at every valid ending. \nPress Enter")
print("count_parentheses("+str(n)+"):", count_parantheses(n))