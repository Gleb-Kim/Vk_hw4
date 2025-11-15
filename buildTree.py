from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None) -> None:
        self.data = val
        self.left = left
        self.right = right


def breadth_tree(rt: Optional['TreeNode']) -> list[int]:
    if rt is None:
        return []
    current_rt = [rt]
    result = []
    while len(current_rt) > 0:
        queue = []
        for current in current_rt:
            result.append(current.data)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        current_rt = queue
    return result

def build_tree(arr: list[int], i: int) -> Optional['TreeNode']:
    if i >= len(arr):
        return None
    rt = TreeNode(arr[i])
    rt.left = build_tree(arr, 2 * i + 1)
    rt.right = build_tree(arr, 2 * i + 2)
    return rt


mas = [8, 9, 11, 7, 16, 3, 1]
tree = build_tree(mas, 0)
print(breadth_tree(tree))
