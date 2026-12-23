class Solution:
    def search(self, nums: List[int], target: int) -> int:
        self.nums = nums
        self.target = target
        if len(nums) == 1:
            return 0 if nums[0] == target else -1
            
        return self.binarySearch(0, len(nums)-1)

    def binarySearch(self, start, end):
        mid = (start + end) // 2
        if self.nums[mid] == self.target:
            return mid
        
        skipLeft = False
        skipRight = False

        # if one side only lefts one element, can rule out this side, whether it contains or not.
        if mid == start:
            skipLeft = True 
        
        if (mid + 1) == end:
            skipRight = True
            
            if self.nums[mid+1] == self.target:
                return mid+1

        # judge which side is sorted, 1 or both sides.
        leftSorted = False
        rightSorted = False
        if self.nums[mid] > self.nums[start]:
            leftSorted = True
        
        if self.nums[mid+1] < self.nums[end]:
            rightSorted = True
        
        # judge target at which side
        if leftSorted:
            if self.nums[start] <= self.target <= self.nums[mid] and not skipLeft:
                # must be left
                return self.binarySearch(start, mid)
            elif not skipRight:
                return self.binarySearch(mid+1, end)
        else:
            if self.nums[mid+1] <= self.target <= self.nums[end] and not skipRight:
                # must be right
                return self.binarySearch(mid+1, end)  
            elif not skipLeft:
                return self.binarySearch(start, mid) 

        return -1