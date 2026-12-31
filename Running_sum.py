class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        L=[]
        total=0
        for i in nums:
            total+=i
            L.append(total)
        return L
