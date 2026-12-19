# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):, get_args
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 0 - 1 - 2 - 3
        # 0   1 - 2 - 3
        # 1 - 0   2 - 3

        prev = None
        while head and head.next:
            tmp = head.next
            head.next = prev
            prev = head
            head = tmp

        if prev:
            head.next = prev
        return head



