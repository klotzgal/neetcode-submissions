# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev, fast, dummy = None, head, ListNode(next=head)
        slow = dummy

        while fast:
            if n > 0:
                n -= 1
            else:
                slow = slow.next

            fast = fast.next

        slow.next = slow.next.next

        return dummy.next