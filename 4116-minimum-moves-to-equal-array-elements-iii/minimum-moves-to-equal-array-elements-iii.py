class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_num=max(nums)

        move=0
        for i in nums:
            move+=max_num-i

        return move