
# 5. Morris Traversal

## 1. Introduction

Morris Traversal is a binary tree traversal technique that works without recursion or an explicit stack.

It uses **temporary links (threads)** inside the tree to remember where to return after processing a left subtree.

### Complexity

| Property        | Complexity |
| --------------- | ---------- |
| Time            | $O(N)$   |
| Auxiliary Space | $O(1)$   |

*Note: The output list itself requires $O(N)$ space.*

### Why Morris Traversal?

| Approach            | Extra Space             |
| ------------------- | ----------------------- |
| Recursive Traversal | $O(H)$ call stack     |
| Iterative Traversal | $O(H)$ explicit stack |
| Morris Traversal    | $O(1)$                |

---

## 2. Main Concept — Threading

### What is an Inorder Predecessor?

The **rightmost node in the current node's left subtree**.

It is the node that comes immediately before the current node in inorder traversal.

Example:

```text
          1
         / \
        2   3
       / \
      4   5
           ↑
      Predecessor of 1
```

For node `1`, the predecessor is `5`.

### Creating a Thread

Normally, node `5` has no right child.

```python
predecessor.right = current
```

This temporarily connects node `5` back to node `1`.

```text
          1
         / \
        2   3
       / \
      4   5
           \
            ─────> 1
```

This temporary connection is called a **thread**.

**Purpose:** It allows us to return to the current node without recursion or a stack.

After returning, we remove the thread:

```python
predecessor.right = None
```

This restores the original tree.

---

## 3. Two Main Cases

### Case 1: Current has no left child

```python
if current.left is None:
    visit(current)
    current = current.right
```

**Why?**

Inorder and Preorder both visit the current node immediately when there is no left subtree.

We then move right.

### Case 2: Current has a left child

First, find its inorder predecessor.

```python
predecessor = current.left

while predecessor.right is not None and predecessor.right != current:
    predecessor = predecessor.right
```

There are two possibilities:

**First encounter — No thread exists**

```python
if predecessor.right is None:
    predecessor.right = current
    current = current.left
```

- Create the temporary thread.
- Move to the left subtree.

**Second encounter — Thread already exists**

```python
else:
    predecessor.right = None
    visit(current)
    current = current.right
```

- Remove the temporary thread.
- Visit current (Inorder only).
- Move to the right subtree.

### Why check `predecessor.right != current`?

We must stop searching when we reach our own thread.

Otherwise, we would follow the thread back to the current node instead of identifying the predecessor.

---

## 4. Morris Inorder Traversal

**File:** `01_morris_inorder_traversal.py`

### Pattern

Threaded Binary Tree

### Traversal Order

$$
\color{#1f6feb}{Left \rightarrow Root \rightarrow Right}
$$

### Key Observation

Inorder visits the root **after completing its left subtree**.

Therefore:

- First encounter: Create thread and move left.
- Second encounter: Remove thread, visit current, and move right.

### Example

```text
          1
         / \
        2   3
       / \
      4   5
```

Expected output:

```python
[4, 2, 5, 1, 3]
```

### Dry Run

| Current | Action                             | Output        |
| ------- | ---------------------------------- | ------------- |
| 1       | Create 5 → 1 thread; go left      |               |
| 2       | Create 4 → 2 thread; go left      |               |
| 4       | No left; move right through thread | 4             |
| 2       | Remove 4 → 2 thread; move right   | 4, 2          |
| 5       | No left; move right                | 4, 2, 5       |
| 1       | Remove 5 → 1 thread; move right   | 4, 2, 5, 1    |
| 3       | No left; move right                | 4, 2, 5, 1, 3 |

### Core Code Pattern

```python
if predecessor.right is None:
    predecessor.right = current
    current = current.left

else:
    predecessor.right = None
    inorder.append(current.data)
    current = current.right
```

---

## 5. Morris Preorder Traversal

**File:** `02_morris_preorder_traversal.py`

### Pattern

Threaded Binary Tree

### Traversal Order

$$
\color{#1f6feb}{Root \rightarrow Left \rightarrow Right}
$$

### Key Observation

Preorder visits the root **before entering its left subtree**.

Therefore:

- First encounter: Visit current, create thread, and move left.
- Second encounter: Remove thread and move right without visiting again.

### Example

```text
          1
         / \
        2   3
       / \
      4   5
```

Expected output:

```python
[1, 2, 4, 5, 3]
```

### Dry Run

| Current | Action                               | Output        |
| ------- | ------------------------------------ | ------------- |
| 1       | Visit; create 5 → 1 thread; go left | 1             |
| 2       | Visit; create 4 → 2 thread; go left | 1, 2          |
| 4       | No left; move right through thread   | 1, 2, 4       |
| 2       | Remove 4 → 2 thread; move right     | 1, 2, 4       |
| 5       | No left; move right                  | 1, 2, 4, 5    |
| 1       | Remove 5 → 1 thread; move right     | 1, 2, 4, 5    |
| 3       | No left; move right                  | 1, 2, 4, 5, 3 |

### Core Code Pattern

```python
if predecessor.right is None:
    preorder.append(current.data)
    predecessor.right = current
    current = current.left

else:
    predecessor.right = None
    current = current.right
```

---

## 6. Inorder vs Preorder

This is the most important comparison.

| Feature          | Morris Inorder | Morris Preorder       |
| ---------------- | -------------- | --------------------- |
| Traversal        | L → Root → R | Root → L → R        |
| First encounter  | Create thread  | Visit + create thread |
| Second encounter | Remove + visit | Remove only           |
| No left child    | Visit          | Visit                 |
| Time             | $O(N)$       | $O(N)$              |
| Auxiliary Space  | $O(1)$       | $O(1)$              |

### The One-Line Difference

**Inorder:**

```python
predecessor.right = current
current = current.left
```

**Preorder:**

```python
preorder.append(current.data)  # Extra visit here
predecessor.right = current
current = current.left
```

Preorder visits the root earlier, so we move the visit operation to the thread-creation branch.

---

## 7. Important Takeaways

1. Morris Traversal avoids recursion and an explicit stack.
2. The inorder predecessor is the rightmost node in the left subtree.
3. A thread temporarily connects the predecessor back to the current node.
4. First encounter: Create a thread.
5. Second encounter: Remove the thread.
6. Inorder visits when removing the thread.
7. Preorder visits when creating the thread.
8. All threads must be removed to restore the original tree.

$$
\boxed{\color{#1f6feb}{\text{Thread} \rightarrow \text{Traverse Left} \rightarrow \text{Remove Thread}}}
$$

**Final memory trick:**

- Inorder = Visit on the second encounter.
- Preorder = Visit on the first encounter.

Both use the same Morris Traversal mechanism. Only the position of the visit operation changes.
