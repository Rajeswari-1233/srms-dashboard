
from dataclasses import dataclass
from typing import Optional, List, Tuple

@dataclass
class Student:
    roll: int
    name: str
    marks: int

class Node:
    def __init__(self, data: Student):
        self.data = data
        self.next: Optional["Node"] = None

class LinkedList:
    """
    Primary store: singly linked list (as per report).
    Also keeps a hash index for O(1) duplicate roll checks.
    Rank list generated using Merge Sort on the linked list.
    Search by roll uses Binary Search over an array (sorted by roll).
    """
    def __init__(self):
        self.head: Optional[Node] = None
        self.index = {}  # roll -> Node

    def insert(self, student: Student) -> bool:
        if student.roll in self.index:
            return False
        node = Node(student)
        node.next = self.head
        self.head = node
        self.index[student.roll] = node
        return True

    def to_list(self) -> List[Student]:
        out = []
        cur = self.head
        while cur:
            out.append(cur.data)
            cur = cur.next
        return out

    # ---- Merge Sort by marks (desc) on linked list ----
    def _split(self, head: Optional[Node]) -> Tuple[Optional[Node], Optional[Node]]:
        if not head or not head.next:
            return head, None
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        middle = slow.next
        slow.next = None
        return head, middle

    def _merge_by_marks_desc(self, a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
        if not a: return b
        if not b: return a
        if a.data.marks >= b.data.marks:
            a.next = self._merge_by_marks_desc(a.next, b)
            return a
        else:
            b.next = self._merge_by_marks_desc(a, b.next)
            return b

    def _merge_sort_by_marks_desc(self, head: Optional[Node]) -> Optional[Node]:
        if not head or not head.next:
            return head
        left, right = self._split(head)
        left = self._merge_sort_by_marks_desc(left)
        right = self._merge_sort_by_marks_desc(right)
        return self._merge_by_marks_desc(left, right)

    def sort_by_marks_desc(self):
        self.head = self._merge_sort_by_marks_desc(self.head)

    # ---- Binary Search by roll (on array) ----
    def binary_search_by_roll(self, roll: int) -> Optional[Student]:
        arr = sorted(self.to_list(), key=lambda s: s.roll)
        lo, hi = 0, len(arr) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid].roll == roll:
                return arr[mid]
            if arr[mid].roll < roll:
                lo = mid + 1
            else:
                hi = mid - 1
        return None
