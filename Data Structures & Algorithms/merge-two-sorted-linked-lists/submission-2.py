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

        # while both of the two nodes point to a node, we compare both lists simutameously to add to the dummy node list
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            elif list2.val < list1.val:
                tail.next = list2
                list2 = list2.next
            else: # the case where both nodes are equal; choose list 1 by default
                tail.next = list1
                list1 = list1.next

            tail = tail.next

        # if only one of the lists' pointers reach the end, point the next pointer to the remaining
        # pointers in the other list
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        return dummy.next # returning the head (remember that dummy is just an empty node)