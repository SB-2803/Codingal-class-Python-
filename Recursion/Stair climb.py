def ways(stairs):
    if stairs < 0:
        return 0
    if stairs == 0:
        return 1
    return ways(stairs -1) + ways(stairs -2)

input("It counts every distinct path up n stairs, 1 or 2 steps at a time. Press Enter")
print(" Ways(3):", ways(3))
print(" Ways(4):", ways(4))
stairs = int(input("Enter number of stairs:"))
input("Stair climb: ways(n) = ways(n-1)+ways(n-2) \n Both branches always combine \nPress Enter")
print("ways("+str(stairs)+"):", ways(stairs))