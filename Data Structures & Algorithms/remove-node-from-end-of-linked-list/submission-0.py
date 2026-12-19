# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr, prev, h = head, None, head

        while head:
            if n > 0:
                n -= 1
            else:
                curr, prev = curr.next, curr

            head = head.next

        if prev:
            prev.next = curr.next
        else:
            h = curr.next

        return h