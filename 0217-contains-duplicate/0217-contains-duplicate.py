class Solution(object):
    def containsDuplicate(self, nums):
        unique_nums = set( nums )

        if len(nums) == len( unique_nums ):
            return False
        return True

'''
    class Solution(object):
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))

        This is the shorter way to get the output 
'''