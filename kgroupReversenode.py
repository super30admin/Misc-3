class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        group_prev = dummy

        while True:
            # Find the kth node to check whether a complete group exists
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # Reverse the current group of k nodes
            prev = group_next
            curr = group_prev.next

            while curr != group_next:
                next_node = curr.next
                curr.next = prev
                prev = curr
                curr = next_node

            # Connect the reversed group back to the previous part
            old_group_start = group_prev.next
            group_prev.next = kth
            group_prev = old_group_start


# Explanation:
# I use a dummy node so it is easier to handle changes starting from the head.
# First, I check whether there are at least k nodes left to reverse.
# If there are fewer than k nodes, I leave them as they are and return the list.
# For a complete group, I reverse the links between the current start and the next group.
# After reversing, I connect the group back to the list and repeat the same steps for the remaining nodes.

# Time Complexity: O(n) - Each node is visited and reversed once.
# Space Complexity: O(1) - I reverse the links using pointers without creating another list.