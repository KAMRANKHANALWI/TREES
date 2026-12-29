
"""
Problem: Morris Inorder Traversal

Pattern: Threaded Binary Tree

Key Observation:
Inorder = Left -> Root -> Right

Morris Traversal uses temporary threads to return to a
node after processing its left subtree, without recursion
or an explicit stack.

Approach:
1. If current has no left child, visit it and move right.
2. Otherwise, find its inorder predecessor.
3. If predecessor.right is None:
   - Create a thread to current.
   - Move to the left child.
4. If predecessor.right points to current:
   - Remove the thread.
   - Visit current.
   - Move to the right child.

Complexity:
Time: O(N)
Auxiliary Space: O(1), excluding the output list.
"""

class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def morris_inorder(root):
    inorder = []
    current = root

    while current:

        # Case 1: No left subtree, so visit and move right
        if current.left is None:
            inorder.append(current.data)
            current = current.right

        else:
            # Find the rightmost node in the left subtree
            predecessor = current.left

            while (
                predecessor.right is not None
                and predecessor.right != current
            ):
                predecessor = predecessor.right

            # First encounter: create a temporary thread
            if predecessor.right is None:
                predecessor.right = current
                current = current.left

            # Second encounter: remove thread and visit current
            else:
                predecessor.right = None
                inorder.append(current.data)
                current = current.right

    return inorder


if __name__ == "__main__":

    # Construct the binary tree
    #
    #         1
    #        / \
    #       2   3
    #      / \
    #     4   5

    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    result = morris_inorder(root)

    print("Morris Inorder Traversal")
    print("-----------------------")
    print("Output:", result)
