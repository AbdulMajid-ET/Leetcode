
class Solution(object):
    def reverseVowels(self, s):
        # Store all vowels (lowercase and uppercase)
        vowels = "aeiouAEIOU"

        # Convert string into a list because strings are immutable
        s = list(s)

        # Initialize two pointers
        left = 0
        right = len(s) - 1

        # Continue until both pointers meet
        while left < right:

            # If left character is not a vowel, move left forward
            if s[left] not in vowels:
                left += 1

            # If right character is not a vowel, move right backward
            elif s[right] not in vowels:
                right -= 1

            else:
                # Both characters are vowels, so swap them
                s[left], s[right] = s[right], s[left]

                # Move both pointers towards the center
                left += 1
                right -= 1

        # Convert the list back into a string and return it
        return "".join(s)


