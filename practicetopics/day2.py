# 1. best time to buy and sell stock

class Solution:
    def maxProfit(self, prices):
        buy = prices[0]
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] < buy:
                buy = prices[i]
            elif prices[i] - buy > profit:
                profit = prices[i] - buy
        return profit
sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4],5))
    

# 2. Remove Duplicates from Sorted Array

class Solution:
    def removeDuplicates(self, nums):
        if not nums:  
            return 0
        j = 0 
        for i in range(1, len(nums)):
            if nums[j] != nums[i]:
                j += 1  
                nums[j] = nums[i]  
        return j + 1 
sol = Solution()
print(sol.removeDuplicate[1,1,2])
    
    
# 3. group anagrams

class Solution(object):
    def groupAnagrams(self, strs):
        groups = {}
        for word in strs:
            key = ''.join(sorted(word))
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())
sol = Solution()
print(sol.groupAnagrams["eat","tea","tan","ate","nat","bat"])


# 4. max number
def find_maxx(arr):                 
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


def count_ch(text):             
    counts={}
    for ch in text:
        counts[ch]=counts.get(ch, 0)+1
    return counts
print(count_ch("aruna"))



def is_anagram(text1,text2):                      
    if len(text1)!=len(text2):
        return False
    else:
        return count_ch(text1)==count_ch(text2)
print(is_anagram("anagram","nagaram"))
print(is_anagram("malayalam","malayalam"))



def longest_word(text):                           #time complexity:O(n^2)
    words=text.split()
    longest=''
    for w in words:
        if len(w)>len(longest):
            longest=w
    return longest
print(longest_word("you look handsome"))



def count_vowel_consonants(text):                   #time complexity:O(n^2)
    vowels=set('aeiouAEIOU')
    v=c=0
    for ch in text:
        if ch.isalpha():
            if ch in vowels: v+=1
            else: c+=1
    return (v,c)
print(count_vowel_consonants("animal"))


def remove_spaces(text):
    result=''
    for ch in text:
        if ch!=' ':
            result+=ch
    return result
print(remove_spaces("put up yourself first"))

def first_non_repeating(text):
    char_counts = count_ch(text)
    for ch in text:
        if char_counts[ch] == 1:
            return ch
    return None
print(first_non_repeating("swiss"))


# pangram
def is_pangram(s):
    s = s.lower()
    for ch in "abcdefghijklmnopqrstuvwxyz":
        if ch not in s:
            return False
    return True
text = input("Enter a sentence: ")
if is_pangram(text):
    print("Pangram")
else:
    print("Not a Pangram")