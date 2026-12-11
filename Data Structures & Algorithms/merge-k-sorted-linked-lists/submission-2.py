# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class NodeWrapper:
    def __init__(self, node):
        self.node = node
    
    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return 

        q = []
        heapq.heapify(q)

        for l in lists:
            if l:
                heapq.heappush(q, NodeWrapper(l))
        
        dummy = res = ListNode(-1)
        while q:
            smallest = heapq.heappop(q)
            res.next = smallest.node
            res = res.next
            if smallest.node.next:
                heapq.heappush(q, NodeWrapper(smallest.node.next))
        return dummy.next
