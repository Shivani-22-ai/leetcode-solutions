# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def findlen(head):
    n = head
    c = 0
    while n != None:
        c+=1
        n = n.next
    return c

class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        l = findlen(head)
        tar = l-n
        k = head
        prev = None
        i = 0
        if tar == 0 and l == 1:
            return None
        while i<tar:
            prev = k
            k = k.next
            i+=1

        prev.next = k.next
        return head

