class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums) - 1 

        while i <= j: 
            mid = (j+i) // 2 
            print(mid)
            if nums[mid] < target: 
                i = mid + 1 
            elif nums[mid] > target: 
                j = mid - 1
            else: 
                return mid
            print(i,j)

        return -1