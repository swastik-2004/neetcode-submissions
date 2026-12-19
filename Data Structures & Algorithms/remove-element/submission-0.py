class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k=0
        for ele in nums:
            if ele!=val:
                nums[k]=ele
                k+=1
        return k
        