"""
https://leetcode.com/problems/reverse-linked-list/?envType=study-plan-v2&envId=leetcode-75
Given the head of a singly linked list, reverse the list, and return the reversed list.

 

Example 1:


Input: head = [1,2,3,4,5]
Output: [5,4,3,2,1]
Example 2:


Input: head = [1,2]
Output: [2,1]
Example 3:

Input: head = []
Output: []
 

Constraints:

The number of nodes in the list is the range [0, 5000].
-5000 <= Node.val <= 5000
 

Follow up: A linked list can be reversed either iteratively or recursively. Could you implement both?"""

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Linkedlist_to_List:
    def linkedlist_to_list(self,head):
        res = []
        while head:
            res.append(head.val)
            head = head.next
        return res
class List_to_LinkedList:
    def list_to_linkedlist(self, lst):
        if not lst:
            return None

        head = ListNode(lst[0])
        curr = head

        for val in lst[1:]:
            curr.next = ListNode(val)
            curr = curr.next

        return head


####################################################
class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
#recursive
        if head == None or head.next == None:
            return head
        reversedSublist = self.reverseList(head.next)
        head.next.next = head
        head.next = None
        return reversedSublist


#iterative
    def reverseList2(self, head: ListNode) -> ListNode:
        prev = None
        curr = head

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        return prev


lst = [1,2,3,4,5]
head = List_to_LinkedList().list_to_linkedlist(lst)
s = Solution()
res = s.reverseList(head)
print(Linkedlist_to_List().linkedlist_to_list(res))  # [5,4,3,2,1]