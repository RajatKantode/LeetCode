class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        s=10
        a_t=True

        while n>=s:
            n-=s
            s-=1
            a_t= not a_t

        return not a_t