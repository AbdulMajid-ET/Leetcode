class Solution(object):
  def missingNumber( self, nums ):
    x = len( nums )
    expected_sum = x * (x + 1) // 2
    actual_sum = sum( nums )
    return expected_sum - actual_sum

    

# I came here to submit my code which will affect my git hub contribution hahaa