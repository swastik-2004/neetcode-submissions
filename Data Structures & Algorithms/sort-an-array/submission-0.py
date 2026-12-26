class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(nums, l, m, r):
            temp = []
            i = l
            j = m + 1
            # Merge the two sorted halves
            while i <= m and j <= r:
                if nums[i] <= nums[j]:
                    temp.append(nums[i])
                    i += 1
                else:
                    temp.append(nums[j])
                    j += 1
            # Append remaining elements
            while i <= m:
                temp.append(nums[i])
                i += 1
            while j <= r:
                temp.append(nums[j])
                j += 1
            # Copy merged elements back into nums
            for k in range(len(temp)):
                nums[l + k] = temp[k]

        def mergesort(nums, l, r):
            if l >= r:
                return
            mid = (l + r) // 2
            mergesort(nums, l, mid)
            mergesort(nums, mid + 1, r)
            merge(nums, l, mid, r)
        mergesort(nums, 0, len(nums) - 1)
        return nums