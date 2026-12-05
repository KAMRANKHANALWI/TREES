
"""
Problem: Construct Binary Tree from Preorder and Inorder Traversal
=================================================================

Given the Preorder and Inorder traversals of a Binary Tree,
construct the original Binary Tree.

Pattern:
--------
Recursive Divide and Conquer

Key Observation:
----------------
Preorder: Root -> Left -> Right
Inorder : Left -> Root -> Right

Preorder's first element gives us the root.
Inorder tells us how the nodes are divided into left and right subtrees.

The Inorder array tells us how many nodes belong to each subtree.
Preorder tells us the root of each subtree.

Assumption:
-----------
All node values are distinct.

Approach:
---------
1. If Preorder is empty, return None.
2. Pick the first element of Preorder as the root.
3. Find the root's position in Inorder.
4. Calculate the size of the left subtree.
5. Divide Preorder and Inorder into left and right subtrees.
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


def build_tree(preorder, inorder):
    """
    Construct a Binary Tree using Preorder and Inorder traversals.

    Args:
        preorder: List of node values in Root -> Left -> Right order.
        inorder: List of node values in Left -> Root -> Right order.

    Returns:
        Root node of the constructed Binary Tree.
    """

    # Base case: No nodes available, so this subtree is empty.
    if not preorder:
        return None

    # Preorder's first element is the root.
    root_value = preorder[0]
    root = TreeNode(root_value)

    # Find the root position in Inorder.
    inorder_root_index = inorder.index(root_value)

    # Number of nodes in the left subtree.
    left_subtree_size = inorder_root_index

    # Inorder tells us how nodes are divided into left and right subtrees.
    left_inorder = inorder[:inorder_root_index]
    right_inorder = inorder[inorder_root_index + 1:]

    # Preorder starts with the root.
    # Use the left subtree size to divide the remaining elements.
    left_preorder = preorder[1:1 + left_subtree_size]
    right_preorder = preorder[1 + left_subtree_size:]

    # Recursively construct the left and right subtrees.
    root.left = build_tree(left_preorder, left_inorder)
    root.right = build_tree(right_preorder, right_inorder)

    return root


def preorder_traversal(root):
    """Return traversal in Root -> Left -> Right order."""

    if root is None:
        return []

    return (
        [root.data]
        + preorder_traversal(root.left)
        + preorder_traversal(root.right)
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

    # Given traversals.
    preorder = [3, 9, 20, 15, 7]
    inorder = [9, 3, 15, 20, 7]

    # Construct the Binary Tree.
    root = build_tree(preorder, inorder)

    print("Constructed Binary Tree")
    print("-----------------------")

    print("Input Preorder    :", preorder)
    print("Input Inorder     :", inorder)

    print("Output Preorder   :", preorder_traversal(root))
    print("Output Inorder    :", inorder_traversal(root))
