"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return head
        
        h, res = head, Node(x=head.val)
        curr, h, d = res, h.next, {h: res} 

        while h:
            curr.next = Node(x=h.val)
            curr = curr.next
            d[h] = curr
            h = h.next            
                
        h, curr = head, res
        
        while h:
            curr.random = d.get(h.random)
            h = h.next
            curr = curr.next

        return res
