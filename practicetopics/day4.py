# ListNode for linked lists
# TreeNode for binary trees
# Node for N-ary trees or graphs (depending on the problem)


class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 1. Reverse Linked List

class Solution(object):
    def reverseList(self, head):
        prev = None
        current = head
        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next
        return prev
sol = Solution()
print(sol.reverseList([1,2,3,4,5]))


# 2. Merge Two Sorted Lists


class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(-1)
        current = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
        current.next = list1 if list1 else list2
        return dummy.next
sol = Solution()
print(sol.mergeTwoLists([1,2,4],[1,3,4]))


# 3. Add two numbers


class Solution(object):
    def addTwoNumbers(self, l1, l2):
        head = ListNode(0)
        temp = head
        carry = 0
        while l1 != None or l2 != None:
            num1 = 0
            num2 = 0
            if l1 != None:
                num1 = l1.val
                l1 = l1.next
            if l2 != None:
                num2 = l2.val
                l2 = l2.next
            s = num1 + num2 + carry
            if s >= 10:
                carry = 1
                s = s - 10
            else:
                carry = 0
            temp.next = ListNode(s)
            temp = temp.next
        if carry == 1:
            temp.next = ListNode(1)
        return head.next
sol = Solution()
print(sol.addTwoNumbers([2,4,3],[5,6,4]))