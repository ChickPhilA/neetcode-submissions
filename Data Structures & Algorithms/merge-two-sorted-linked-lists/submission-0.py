# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # Creating a new list with a dummy node
        dummy = ListNode()
        tail = dummy

        temp1 = list1
        temp2 = list2

        # while both of the two nodes point to a node, we compare both lists simutameously to add to the dummy node list
        while temp1 and temp2:
            if temp1.val < temp2.val:
                tail.next = temp1
                tail = temp1
                temp1 = temp1.next
            elif temp2.val < temp1.val:
                tail.next = temp2
                tail = temp2
                temp2 = temp2.next
            else: # the case where both nodes are equal; choose list 1 by default
                tail.next = temp1
                tail = temp1
                temp1 = temp1.next


        if temp1:
            tail.next = temp1
        elif temp2:
            tail.next = temp2

        # moving the head to the very first node of the list
        dummy = dummy.next 

        return dummy