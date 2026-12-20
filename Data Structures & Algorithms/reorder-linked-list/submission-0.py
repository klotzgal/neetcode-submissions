# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return None
        # [0, 1, 2, 3, 4, 5, 6]
        # поиск середины и раздение
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        l1, l2, slow.next = head, slow.next, None
        # [0, 1, 2, 3]
        # [4, 5, 6]
        
        self.print_list(l1)
        self.print_list(l2)
        
        # разворот 2 списка
        # [4, 5, 6]
        prev, curr = None, l2
        while curr:
            prev, curr.next, curr = curr, prev, curr.next
        l2 = prev
        self.print_list(prev)
        
        # мердж
        # [0, 1, 2, 3]
        # [6, 5, 4]
        head = l1
        while l1 and l2:
            l1_next, l2_next, l2.next, l1.next = l1.next, l2.next, l1.next, l2
            l1, l2 = l1_next, l2_next

        self.print_list(head)




    def print_list(self, l):
        l1 = l
        while l1:
            print(l1.val, end=' ')
            l1 = l1.next
        print()
        
