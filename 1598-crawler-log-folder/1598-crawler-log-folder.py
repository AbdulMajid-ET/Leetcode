class Solution(object):
    def minOperations(self, logs):
        depth = 0

        for op in logs:
            if op == "../":
                # Do not go below 0 when already at the main folder
                if depth > 0:
                    depth -= 1
            elif op == "./":
                # Stay in the current folder
                pass
            else:
                # Moving into a child folder increases depth by 1
                depth += 1

        return depth