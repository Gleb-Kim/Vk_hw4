from typing import Optional


class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None) -> None:
        self.data = val
        self.left = left
        self.right = right


def build_tree(arr: list[int], i: int) -> Optional['TreeNode']:
    if i >= len(arr):
        return None
    rt = TreeNode(arr[i])
    rt.left = build_tree(arr, 2 * i + 1)
    rt.right = build_tree(arr, 2 * i + 2)
    return rt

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

def depth_traversal(rt: Optional[TreeNode], res: list[int]) -> list[int]:
    if rt is None:
        return res
    depth_traversal(rt.left, res)
    res.append(rt.data)
    depth_traversal(rt.right, res)
    return res

def is_symmetric(rt: Optional['TreeNode']) -> bool:
    if rt is None:
        return True
    queue = [rt]
    while len(queue) > 0:
        queue_len = len(queue)
        for i in range(queue_len):
            if queue[i] is None and queue[queue_len - i - 1] is None:
                continue
            if queue[i] is None or queue[queue_len - i - 1] is None:
                return False
            if queue[i].data != queue[queue_len - i - 1].data:
                return False
            queue.append(queue[i].left)
            queue.append(queue[i].right)
        queue = queue[queue_len:]
    return True

def is_symmetric_dfs(rt: Optional[TreeNode]) -> bool:
    if rt is None:
        return True
    data = []
    data = depth_traversal(rt, data)
    n = len(data)
    for i in range(n // 2):
        if data[i] != data[n - 1]:
            return False
        n -= 1
    return True


mas = [3, 8, 8, 9, 6, 6, 9]
tree = build_tree(mas, 0)
print(breadth_tree(tree))
print(is_symmetric(tree))
print(is_symmetric_dfs(tree))
