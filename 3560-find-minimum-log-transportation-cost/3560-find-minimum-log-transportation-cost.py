class Solution(object):
    def minCuttingCost(self, n, m, k):
        """
        :type n: int
        :type m: int
        :type k: int
        :rtype: int
        """
        ans = 0
        if n > k:
            ans += k * (n - k)
        if m > k:
            ans += k * (m - k)
        return ans
