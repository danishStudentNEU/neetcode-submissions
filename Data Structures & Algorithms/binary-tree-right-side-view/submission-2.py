# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        list = []
        queue = deque()
        if root:
            queue.append(root)
        
        while len(queue) > 0:
            subList=[]
            for i in range(len(queue)):
                newNode = queue.popleft()
                subList.append(newNode.val)
                if newNode.left :
                    queue.append(newNode.left)
                if newNode.right :
                    queue.append(newNode.right)
            length = len(subList)
            list.append(subList[length-1])
        return list