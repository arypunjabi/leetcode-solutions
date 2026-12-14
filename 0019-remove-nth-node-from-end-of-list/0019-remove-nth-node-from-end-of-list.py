# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        firstGo = head
        runningLen = 0

        while firstGo:
            runningLen += 1
            firstGo = firstGo.next
        
        if runningLen-n == 0:
            return head.next
        
        secondGo = head
        prev = None
        for i in range(runningLen- n):
            prev = secondGo
            secondGo = secondGo.next
        
        prev.next = secondGo.next
        secondGo.next = None

        return head