# Binary Tree Construction

## 1. Requirements for Unique Binary Tree

A binary tree can be uniquely constructed using certain combinations of traversals.

### Traversal Combinations

| Traversal Combination | Unique Tree? | Key Reason                                                           |
| --------------------- | ------------ | -------------------------------------------------------------------- |
| Preorder + Inorder    | Yes          | Preorder identifies root; Inorder separates left and right subtrees  |
| Postorder + Inorder   | Yes          | Postorder identifies root; Inorder separates left and right subtrees |
| Preorder + Postorder  | Not always   | A single child can be either left or right                           |

**Assumption:** All node values are distinct.

### Key Observation

- **Preorder:** Root → Left → Right
- **Inorder:** Left → Root → Right
- **Postorder:** Left → Right → Root

Preorder and Postorder alone do not always determine the exact structure of a binary tree.

---

## 2. Construct Binary Tree from Preorder + Inorder

**File:** `02_construct_from_preorder_inorder.py`

### Pattern

Recursive Divide and Conquer

### Key Observation

- Preorder tells us the root of each subtree.
- Inorder tells us how many nodes belong to each subtree.

$$
\color{#1f6feb}{\text{Preorder: Root comes first}}
$$

$$
\color{#1f6feb}{\text{Inorder: Root separates Left and Right}}
$$

### Example

```text
Preorder = [3, 9, 20, 15, 7]
Inorder  = [9, 3, 15, 20, 7]
```

**Step 1: Find the root**

The first element of Preorder is `3`.

```text
Preorder = [3, 9, 20, 15, 7]
           ↑
          Root
```

**Step 2: Split Inorder around the root**

```text
Inorder = [9] | 3 | [15, 20, 7]
```

```text
        3
       / \
      9   20
         /  \
        15   7
```

**Step 3: Determine subtree sizes**

The left subtree has 1 node.

```text
Left Preorder  = [9]
Right Preorder = [20, 15, 7]
```

Repeat the same process recursively for each subtree.

### Algorithm

1. Take the first element of Preorder as root.
2. Find the root in Inorder.
3. Split Inorder into left and right subtrees.
4. Use the left subtree size to split Preorder.
5. Recursively construct the left and right children.

### Complexity

| Complexity      | Value            |
| --------------- | ---------------- |
| Time            | O(N²) worst case |
| Auxiliary Space | O(N)             |

The O(N²) time comes from repeated `inorder.index()` searches and list slicing.

---

## 3. Construct Binary Tree from Postorder + Inorder

**File:** `03_construct_from_postorder_inorder.py`

### Pattern

Recursive Divide and Conquer

### Key Observation

- Postorder tells us the root of each subtree.
- Inorder tells us how many nodes belong to each subtree.

$$
\color{#1f6feb}{\text{Postorder: Root comes last}}
$$

$$
\color{#1f6feb}{\text{Inorder: Root separates Left and Right}}
$$

### Example

```text
Postorder = [9, 15, 7, 20, 3]
Inorder   = [9, 3, 15, 20, 7]
```

**Step 1: Find the root**

The last element of Postorder is `3`.

**Step 2: Split Inorder**

```text
Inorder = [9] | 3 | [15, 20, 7]
```

**Step 3: Split Postorder**

```text
Left Postorder  = [9]
Right Postorder = [15, 7, 20]
```

```text
        3
       / \
      9   20
         /  \
        15   7
```

### Algorithm

1. Take the last element of Postorder as root.
2. Find the root in Inorder.
3. Split Inorder into left and right subtrees.
4. Split Postorder using the left subtree size.
5. Recursively construct the left and right children.

**Important:** Unlike Preorder construction, Postorder construction takes the root from the end of the traversal.

### Complexity

| Complexity      | Value            |
| --------------- | ---------------- |
| Time            | O(N²) worst case |
| Auxiliary Space | O(N)             |

---

## 4. Serialize and Deserialize Binary Tree

**File:** `04_serialize_deserialize_binary_tree.py`

### Pattern

BFS / Level Order Traversal

### Serialization

Serialization converts a binary tree into a string representation.

### Deserialization

Deserialization reconstructs the original binary tree from the serialized string.

### Key Observation

$$
\color{#1f6feb}{\text{BFS + None markers preserve tree structure}}
$$

Missing children must be represented using `None`.

### Example Tree

```text
        1
       / \
      2   3
         / \
        4   5
```

### Serialized Representation

```python
"1,2,3,None,None,4,5,None,None,None,None"
```

### Serialization Algorithm

1. Initialize a queue with the root.
2. Remove the front node.
3. If the node is `None`, append `"None"`.
4. Otherwise, append its value.
5. Add its left and right children to the queue.
6. Continue until the queue is empty.

### Deserialization Algorithm

1. Split the serialized string into values.
2. Create the root from the first value.
3. Initialize a queue with the root.
4. For each parent node, read the next two values.
5. Create its left and right children unless the value is `"None"`.
6. Add newly created children to the queue.
7. Continue until the tree is reconstructed.

### Why `None` Markers?

Without `None` markers, the exact structure of the binary tree cannot always be preserved.

For example:

```text
Tree A:       Tree B:

    1             1
   /               \
  2                 2
```

Both have the same level-order values `[1, 2]`, but their structures differ.

### Complexity

| Operation   | Time | Space |
| ----------- | ---- | ----- |
| Serialize   | O(N) | O(N)  |
| Deserialize | O(N) | O(N)  |

---

## 5. Quick Revision

| Problem                          | Root Identification       | Subtree Separation | Pattern     |
| -------------------------------- | ------------------------- | ------------------ | ----------- |
| Unique Binary Tree Requirements  | Traversal combination     | Inorder            | Theory      |
| Preorder + Inorder Construction  | First element of Preorder | Inorder            | Recursion   |
| Postorder + Inorder Construction | Last element of Postorder | Inorder            | Recursion   |
| Serialize + Deserialize          | BFS level order           | `None` markers     | Queue / BFS |

### Important Concepts

- Preorder identifies the root first.
- Postorder identifies the root last.
- Inorder divides the tree into left and right subtrees.
- Subtree size helps split the other traversal.
- Serialization converts a tree into a storable representation.
- Deserialization reconstructs the tree.
- BFS and `None` markers preserve the structure during serialization.

$$
\boxed{\color{#1f6feb}{\text{Root Identification + Subtree Separation = Tree Construction}}}
$$
