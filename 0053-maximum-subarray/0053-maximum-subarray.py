class Solution(object):
    def maxSubArray(self, nums):

        # Intialize both variables with the 1st element offfff the aray
        current_sum = nums[0]
        max_sum = nums[0]

        # Start looping from the second element because we already used the first element.
        for num in nums[1:]:
            # Decide whether to start a new subarray or continue adding to the previous subarray.
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)

        return max_sum

