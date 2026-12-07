class Solution(object):
    def isSameTree(self, p, q):

        # Case 1: Both nodes are empty
        if p is None and q is None:
            return True

        # Case 2: Only one node is empty
        if p is None or q is None:
            return False

        # Case 3: Node values are different
        if p.val != q.val:
            return False

        # Case 4: Compare left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))