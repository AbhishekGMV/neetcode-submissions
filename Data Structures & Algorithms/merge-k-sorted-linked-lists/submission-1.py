# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return 

        q = []
        c = 0
        heapq.heapify(q)

        for l in lists:
            if l:
                heapq.heappush(q, [l.val, c, l])
                c += 1
        
        dummy = res = ListNode(-1)
        while q:
            v, c, smallest = heapq.heappop(q)
            res.next = smallest
            res = res.next
            if smallest.next:
                heapq.heappush(q, [smallest.next.val, c, smallest.next])
                c += 1
        return dummy.next
