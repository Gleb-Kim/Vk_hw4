from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None) -> None:
        self.data = val
        self.left = left
        self.right = right


def build_tree_v2(arr: list[int], i: int) -> Optional['TreeNode']:
    if i >= len(arr) or arr[i] is None:
        return None
    rt = TreeNode(arr[i])
    rt.left = build_tree_v2(arr, 2 * i + 1)
    rt.right = build_tree_v2(arr, 2 * i + 2)
    return rt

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

def is_same_tree(a: Optional['TreeNode'], b: Optional['TreeNode']) -> bool:
    if a is None and b is None:
        return True
    if a is None or b is None or a.data != b.data:
        return False
    return is_same_tree(a.left, b.left) and is_same_tree(a.right, b.right)


mas1 = [16, 12, 18, None, 15, None, 17]
mas2 = [16, 12, 18, None, 15, None, 17]
mas3 = [16, 11, 18, None, 15, None, 21]
tree1 = build_tree_v2(mas1, 0)
tree2 = build_tree_v2(mas2, 0)
tree3 = build_tree_v2(mas3, 0)
print(is_same_tree(tree1, tree2))
print(is_same_tree(tree1, tree3))
