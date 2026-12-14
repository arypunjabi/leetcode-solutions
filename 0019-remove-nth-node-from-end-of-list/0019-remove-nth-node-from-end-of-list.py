# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        fast = head
        slow = head
        prev = head

        for i in range(n):
            fast = fast.next

        if not fast:
            return head.next
        while fast:
            fast = fast.next
            prev = slow
            slow = slow.next
        prev.next = slow.next

        return head