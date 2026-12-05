
"""
Problem: Construct Binary Tree from Postorder and Inorder Traversal
==================================================================

Given Postorder and Inorder traversals, reconstruct the Binary Tree.

Pattern:
--------
Recursive Divide and Conquer

Key Observation:
----------------
Postorder: Left -> Right -> Root
Inorder  : Left -> Root -> Right

Postorder's last element gives us the root.
Inorder tells us how the nodes are divided into left and right subtrees.

The Inorder array tells us how many nodes belong to each subtree.
Postorder tells us the root of each subtree.

Assumption:
-----------
All node values are distinct.

Approach:
---------
1. If Postorder is empty, return None.
2. Pick the last element of Postorder as the root.
3. Find the root's position in Inorder.
4. Calculate the size of the left subtree.
5. Divide Postorder and Inorder into left and right subtrees.
6. Recursively construct both subtrees.
7. Return the root.

Complexity:
-----------
Time: O(N^2) in the worst case due to inorder.index() and slicing.
Space: O(N) for the constructed tree and recursion.
"""


class TreeNode:
    """Represents a node in a Binary Tree."""

    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def build_tree(postorder, inorder):
    """Construct a Binary Tree using Postorder and Inorder."""

    # Base case: No nodes available.
    if not postorder:
        return None

    # Postorder's last element is the root.
    root_value = postorder[-1]
    root = TreeNode(root_value)

    # Find the root position in Inorder.
    inorder_root_index = inorder.index(root_value)

    # Number of nodes in the left subtree.
    left_subtree_size = inorder_root_index

    # Split Inorder into left and right subtrees.
    left_inorder = inorder[:inorder_root_index]
    right_inorder = inorder[inorder_root_index + 1:]

    # Split Postorder.
    # Left subtree comes first, then right subtree, then root.
    left_postorder = postorder[:left_subtree_size]
    right_postorder = postorder[left_subtree_size:-1]

    # Recursively construct both subtrees.
    root.left = build_tree(left_postorder, left_inorder)
    root.right = build_tree(right_postorder, right_inorder)

    return root


def postorder_traversal(root):
    """Return traversal in Left -> Right -> Root order."""

    if root is None:
        return []

    return (
        postorder_traversal(root.left)
        + postorder_traversal(root.right)
        + [root.data]
    )


def inorder_traversal(root):
    """Return traversal in Left -> Root -> Right order."""

    if root is None:
        return []

    return (
        inorder_traversal(root.left)
        + [root.data]
        + inorder_traversal(root.right)
    )


if __name__ == "__main__":

    postorder = [9, 15, 7, 20, 3]
    inorder = [9, 3, 15, 20, 7]

    root = build_tree(postorder, inorder)

    print("Constructed Binary Tree")
    print("-----------------------")

    print("Input Postorder   :", postorder)
    print("Input Inorder     :", inorder)

    print("Output Postorder  :", postorder_traversal(root))
    print("Output Inorder    :", inorder_traversal(root))
