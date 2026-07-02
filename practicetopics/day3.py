# 1. Binary search

class Solution(object):
    def search(self, nums, target):
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2   
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1
sol = Solution()
print(sol.maxProfit([-1,0,3,5,9,12],9))

    

# 2. Search insert position


class Solution(object):
    def searchInsert(self, nums, target):
        start = 0
        end = len(nums) -1
        mid = 0
        while(start <= end): 
            mid = start + ( end - start)/2
            if(nums[mid] == target): 
                return mid
            elif(nums[mid] < target): 
                start = mid + 1
            else:
                end = mid - 1
        return start
sol = Solution()
print(sol.searchInsert[1,3,5,6],5)



# Search in rotation sorted array


class Solution:
    def search(self, nums, target):
        s, e = 0, len(nums) - 1
        while s <= e:
            mid = s + (e - s) // 2
            if nums[mid] == target:
                return mid
            if nums[s] <= nums[mid]:
                if nums[s] <= target <= nums[mid]:
                    e = mid - 1
                else:
                    s = mid + 1
            else:
                if nums[mid] <= target <= nums[e]:
                    s = mid + 1
                else:
                    e = mid - 1
        return -1
sol = Solution()
print(sol.search[4,5,6,7,0,1,2],0)