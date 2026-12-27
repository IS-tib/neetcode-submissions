# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        lf = []
        curr = head
        while curr:
            lf.append(curr)
            curr = curr.next
        res = []
        i = 0
        j = len(lf)-1
        while i < j:
            lf[i].next = lf[j]
            i += 1
            if i >= j:
                break
            lf[j].next = lf[i]
            j -= 1
        lf[i].next = None


        