list1 = []
n=int(input("Enter number of elements: "))

for i in range(n):
    ele=int(input("Enter element: "))
    list1.append(ele)

list1.sort()
print("Sorted list:", list1)
AC_ID=int(input("Enter AC_ID to be searched: "))

Found = False
left = 0
right = n-1

while left <= right:
    mid = (left + right)//2
    if list1[mid]==AC_ID:
        print(AC_ID,"Element found at index {mid}")
        Found = True
        break;
    elif list1[mid]<AC_ID:
        left = mid+1
    else:
        right = mid-1

if not Found:
    print("Element not found")