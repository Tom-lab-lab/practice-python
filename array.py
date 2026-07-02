def find_maxx(arr):                 #max number
    result=arr[0]
    for x in arr:
        if x>result:
            result=x                #time complexity: O(n^2)
    return result
print(find_maxx([3,4,5,7,9,1]))


def sum(arr):                 #sum of an array
    total=0
    for x in arr:                   #time complexity:O(n)
        total+=x
    return total
print(sum([2,7,8,9,3,6]))
print(sum([100,200,300,400,500]))


def reverse_array(arr):
    result=[]
    for i in range(len(arr)-1,-1,-1):   #time complexity:O(n)
        result.append(arr[i])
    return  result
print(reverse_array([12,45,76,90,27]))



def find_second_largest(arr):
    first=second =float('-inf')
    for x in arr:
        if x>first:
            second=first
            first=x
        elif first>x>second:
            second=x
    return second

sec = float('inf')
print(sec)
print( sec < -100)



def remove_duplicate(arr):
    seen=set()
    result=[]                               #time complexity:O(n^2)
    for x in arr:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result
print(remove_duplicate([10,20,30,40,50,10]))


def rotate_arr(arr,k):
    n=len(arr)
    k%=n
    return arr[-k:]+arr[:-k] if k else arr[:]



def rotate_array(arr, k):
    k %= len(arr)
    return arr[-k:] + arr[:-k]


print(rotate_arr([1,2,3,3,5],2))                #O(n) -time complexity
print(rotate_array([1,2,3,4,5],2))              #O(1) - space complexity



def merge_sort(arr1,arr2):
    i=0
    j=0
    result=[]
    while i<len(arr1) and j<len(arr2):              #O(n log n)
        if arr1[i] <= arr2[j]:
            result.append(arr1[i]);
            i+=1
        else:
            result.append(arr2[j]);
            j+=1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result
arr1=[10,20,30,40,50]
arr2=[10,20,30,40,50]
print(merge_sort(arr1,arr2))
def sum(arr):                
    total=0
    for x in arr:                   
        total+=x
    return total
def missing_number(arr,n):
    sum=n*(n+1)//2
    return sum-globals()['sum'](arr)
arr=[1,2,4,5,6]
n=6
print(missing_number(arr,n)) 


def move_zero(arr):
    result=[x for x in arr if x!=0]
    result.extend([0]*(len(arr)-len(result)))
    return result

print(move_zero([2,3,4,0,6,0,6,7]))