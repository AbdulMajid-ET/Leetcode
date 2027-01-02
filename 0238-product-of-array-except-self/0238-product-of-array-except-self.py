class Solution( object ):
    def productExceptSelf( self, nums ):
        answer = [1] * len( nums )

        prefix = 1

        for i in range( len( nums ) ):
            answer[ i ] = prefix
            prefix *= nums[ i ]

        suffix = 1

        for i in range( len( nums ) -1, -1, -1 ):
            answer[ i ] *= suffix
            suffix *= nums[ i ]

        return answer

'''
    - Time: O(n)
    - Extra space: O(1), excluding the output array.
'''

'''
    Prefix means the product (multiplication) of all the elements present to the left of the current element, while Suffix means the product of all the elements present to the right of the current element. In LeetCode #238, we calculate the prefix and suffix products for each element and multiply them together to get the final answer, excluding the current element itself. For example, in [1, 2, 3, 4], when the current element is 3, its prefix is 1 × 2 = 2 and its suffix is 4. Therefore, the answer is 2 × 4 = 8. 💡
'''

