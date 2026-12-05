
"""
Problem: Requirements for Unique Binary Tree
============================================

Goal:
-----
Understand which combinations of Binary Tree traversals are sufficient
to uniquely reconstruct the original Binary Tree.

We are not implementing tree construction algorithms in this file.
Instead, we are studying the information provided by each traversal
and demonstrating why some combinations are unique while others
are ambiguous.

Key Observations:
-----------------
1. Preorder  : Root -> Left -> Right
               The first element is the root.

2. Inorder   : Left -> Root -> Right
               The root separates the left and right subtrees.

3. Postorder : Left -> Right -> Root
               The last element is the root.

Requirements (assuming distinct node values):
---------------------------------------------
- Preorder + Inorder  -> Unique Binary Tree
- Postorder + Inorder -> Unique Binary Tree
- Preorder + Postorder -> Not always unique

Why?
----
Inorder tells us how the nodes are divided into left and right subtrees.
Preorder or Postorder helps us identify the root.

However, Preorder + Postorder alone cannot always determine whether
a single child belongs to the left or right side.

Example:
--------
Tree A:       Tree B:

    1             1
   /               \
  2                 2

Both trees have:
Preorder  = [1, 2]
Postorder = [2, 1]

Therefore, Preorder + Postorder is not always sufficient
to uniquely identify a Binary Tree.

Approach:
---------
1. Create two different trees with the same Preorder and Postorder.
2. Display their traversals.
3. Summarize which traversal combinations guarantee uniqueness.

Complexity:
-----------
Traversal of a tree takes O(N) time.
Each traversal uses O(N) space for the output list.
"""


class TreeNode:
    """Represents a node in a Binary Tree."""

    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


def preorder_traversal(root):
    """Root -> Left -> Right"""
    result = []

    def traverse(node):
        if node is None:
            return

        result.append(node.data)
        traverse(node.left)
        traverse(node.right)

    traverse(root)
    return result


def inorder_traversal(root):
    """Left -> Root -> Right"""
    result = []

    def traverse(node):
        if node is None:
            return

        traverse(node.left)
        result.append(node.data)
        traverse(node.right)

    traverse(root)
    return result


def postorder_traversal(root):
    """Left -> Right -> Root"""
    result = []

    def traverse(node):
        if node is None:
            return

        traverse(node.left)
        traverse(node.right)
        result.append(node.data)

    traverse(root)
    return result


if __name__ == "__main__":

    # --------------------------------------------------
    # Example 1: Demonstrating ambiguity
    # Preorder + Postorder is not always unique.
    # --------------------------------------------------

    # Tree A: Node 2 is the left child of node 1.
    tree_a = TreeNode(1)
    tree_a.left = TreeNode(2)

    # Tree B: Node 2 is the right child of node 1.
    tree_b = TreeNode(1)
    tree_b.right = TreeNode(2)

    print("Example 1: Preorder + Postorder")
    print("--------------------------------")

    print("Tree A Preorder  :", preorder_traversal(tree_a))
    print("Tree A Postorder :", postorder_traversal(tree_a))

    print()

    print("Tree B Preorder  :", preorder_traversal(tree_b))
    print("Tree B Postorder :", postorder_traversal(tree_b))

    print()

    print("Both traversal combinations are identical.")
    print("But Tree A has a left child and Tree B has a right child.")
    print("Therefore, Preorder + Postorder is not always unique.")

    # --------------------------------------------------
    # Example 2: Traversal combinations
    # --------------------------------------------------

    # A sample tree:
    #
    #         1
    #        / \
    #       2   3

    sample_tree = TreeNode(1)
    sample_tree.left = TreeNode(2)
    sample_tree.right = TreeNode(3)

    print("\nExample 2: Traversal Combinations")
    print("--------------------------------")

    print("Preorder  :", preorder_traversal(sample_tree))
    print("Inorder   :", inorder_traversal(sample_tree))
    print("Postorder :", postorder_traversal(sample_tree))

    # --------------------------------------------------
    # Final Summary
    # --------------------------------------------------

    print("\nRequirements for Unique Binary Tree")
    print("----------------------------------")

    print("Preorder + Inorder   : Unique")
    print("Postorder + Inorder  : Unique")
    print("Preorder + Postorder : Not always unique")
