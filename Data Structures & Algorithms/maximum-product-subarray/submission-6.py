class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        fin_max = max(nums)
        fin_min = min(nums)

        res = max(nums)

        cur_max = 1
        cur_min = 1 

        for n in nums:
            if n == 0 :
                cur_min, cur_max = 1, 1
                continue
            
            tmp = cur_max*n
            cur_max = max(cur_max*n, n*cur_min, n)
            cur_min = min(tmp, n*cur_min ,n)
            
            res = max(res, cur_max)

        return res
