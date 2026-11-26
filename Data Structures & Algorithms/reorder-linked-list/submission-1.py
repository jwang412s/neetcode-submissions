# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #find middle
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        #split in two halves
        secondList = slow.next
        slow.next = None

        #reverse second
        prev = None
        while secondList:
            next = secondList.next
            secondList.next = prev
            prev = secondList
            secondList = next
        secondList = prev


        #merge alternatively
        first = head
        while secondList:
            temp1 = first.next
            temp2 = secondList.next
            first.next = secondList
            secondList.next = temp1
            first = temp1
            secondList = temp2
            
