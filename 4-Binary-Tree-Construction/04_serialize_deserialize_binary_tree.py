"""
Problem: Serialize and Deserialize Binary Tree

Pattern: BFS / Level Order Traversal

Key Observation:
Serialization stores each node level by level.
None markers preserve the exact structure of the tree.

Approach:
1. Serialize using a queue and level-order traversal.
2. Deserialize by creating nodes level by level.
3. Use None markers to identify missing children.

Complexity:
Time: O(N) for serialization and deserialization.
Space: O(N) for the queue and serialized data.
"""

from collections import deque


class TreeNode:
    def __init__(self, value):
        self.data = value
        self.left = None
        self.right = None


class Codec:

    def serialize(self, root):
        """Convert a binary tree into a string."""

        if root is None:
            return ""

        result = []
        queue = deque([root])

        while queue:
            node = queue.popleft()

            if node is None:
                result.append("None")
                continue

            result.append(str(node.data))

            queue.append(node.left)
            queue.append(node.right)

        return ",".join(result)

    def deserialize(self, data):
        """Convert a serialized string back into a binary tree."""

        if not data:
            return None

        values = data.split(",")

        root = TreeNode(int(values[0]))
        queue = deque([root])

        index = 1

        while queue:
            node = queue.popleft()

            # Reconstruct the left child
            if values[index] != "None":
                node.left = TreeNode(int(values[index]))
                queue.append(node.left)

            index += 1

            # Reconstruct the right child
            if values[index] != "None":
                node.right = TreeNode(int(values[index]))
                queue.append(node.right)

            index += 1

        return root


def inorder_traversal(root):
    if root is None:
        return []

    return inorder_traversal(root.left) + [root.data] + inorder_traversal(root.right)


def level_order_traversal(root):
    if root is None:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        result.append(node.data)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return result


if __name__ == "__main__":

    # Construct the original tree
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(5)

    codec = Codec()

    # Serialization
    serialized = codec.serialize(root)

    # Deserialization
    reconstructed_root = codec.deserialize(serialized)

    print("Serialize and Deserialize Binary Tree")
    print("------------------------------------")
    print("Serialized Tree       :", serialized)
    print("Original Level Order  :", level_order_traversal(root))
    print("Reconstructed Level Order:", level_order_traversal(reconstructed_root))
    print("Original Inorder      :", inorder_traversal(root))
    print("Reconstructed Inorder :", inorder_traversal(reconstructed_root))
