from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None) -> None:
        self.data = val
        self.left = left
        self.right = right

def breadth_tree_v2(rt: Optional['TreeNode']) -> list[int]:
    if rt is None:
        return []
    result = []
    queue = [rt]
    while queue:
        node = queue.pop(0)
        if node is None:
            result.append(None)
            continue
        result.append(node.data)
        queue.append(node.left)
        queue.append(node.right)
    while result and result[-1] is None:
        result.pop()
    return result

def min_depth(rt: Optional['TreeNode']) -> int:
    if rt is None:
        return 0
    if rt.left is None:
        return 1 + min_depth(rt.right)
    if rt.right is None:
        return 1 + min_depth(rt.left)
    return 1 + min(min_depth(rt.left), min_depth(rt.right))


n7 = TreeNode(7)
n9_leaf = TreeNode(9)
n2 = TreeNode(2, n7)
n9 = TreeNode(9, n9_leaf)
n6 = TreeNode(6)
n8 = TreeNode(8, n2, n9)
n16 = TreeNode(16, n6)
tree = TreeNode(11, n8, n16)
print(breadth_tree_v2(tree))
print(min_depth(tree))
