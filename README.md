
# Binary Trees — DSA

Python implementations of Binary Tree problems from the **Striver A2Z DSA Sheet** and **Take U Forward (TUF)** playlist.

## Repository Structure

```text
TREES/
│
├── README.md
│
├── 1-Binary-Tree-Basics/
│   └── notes.md
│
├── 2-Binary-Tree-Medium/
│   └── notes.md
│
├── 3-Binary-Tree-Views-and-Paths/
│   └── notes.md
│
├── 4-Binary-Tree-Construction/
│   └── notes.md
│
└── 5-Morris-Traversal/
    └── notes.md
```

Each section contains individual Python solutions and a `notes.md` file covering the relevant concepts, approaches, complexity analysis, and important observations.

## Topics Covered

| Section                        | Topics                                                                                                                                 |
| ------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Binary Tree Basics          | Preorder, Inorder, Postorder, Level Order Traversal                                                                                    |
| 2. Binary Tree Medium          | Height, Balanced Tree, Diameter, Maximum Path Sum, Symmetry, Children Sum Property                                                     |
| 3. Binary Tree Views and Paths | Zigzag, Boundary, Vertical, Top/Bottom/Left/Right Views, Root-to-Leaf Paths, LCA, Width, Distance K, Burning Tree, Flatten Binary Tree |
| 4. Binary Tree Construction    | Unique Tree Requirements, Preorder + Inorder, Postorder + Inorder, Serialize and Deserialize                                           |
| 5. Morris Traversal            | Morris Inorder and Morris Preorder                                                                                                     |

## Section-wise Notes

Detailed notes for each section, including approaches, visual examples, dry runs, code patterns, and complexity analysis.

| Section                                   | Notes                                                                                                                                             |
| ----------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **01. Binary Tree Basics**          | [View Notes](1-Binary-Tree-Basics/notes.md) — Fundamental tree traversals, recursive implementations, and traversal patterns.                     |
| **02. Binary Tree Medium**          | [View Notes](2-Binary-Tree-Medium/notes.md) — Tree height, balance, diameter, path sum, symmetry, and tree properties.                            |
| **03. Binary Tree Views and Paths** | [View Notes](3-Binary-Tree-Views-and-Paths/notes.md) — Tree views, vertical and boundary traversal, path problems, LCA, and tree transformations. |
| **04. Binary Tree Construction**    | [View Notes](4-Binary-Tree-Construction/notes.md) — Unique tree requirements, construction from traversals, and serialization/deserialization.    |
| **05. Morris Traversal**            | [View Notes](5-Morris-Traversal/notes.md) — Threaded binary trees, Morris Inorder, Morris Preorder, and O(1) auxiliary space traversal.           |

## Implementation Details

- **Language:** Python 3
- Each problem is implemented in a separate `.py` file.
- Solutions use standalone implementations with a `TreeNode` class.
- Test cases and execution examples are included under `if __name__ == "__main__":`.
- Section-wise notes are maintained in Markdown.

## References

- [Striver A2Z DSA Sheet](https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/)
- [Take U Forward — YouTube](https://www.youtube.com/@takeUforward)
