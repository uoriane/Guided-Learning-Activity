# linked_list.py
from __future__ import annotations
from typing import Any, Optional, Iterable, Iterator


class Node:
    """A node in a singly linked list."""
    __slots__ = ("value", "next")

    def __init__(self, value: Any, next: Optional["Node"] = None):
        self.value = value
        self.next = next

    def __repr__(self) -> str:
        return f"Node({self.value!r})"


class LinkedList:
    """
    Singly linked list implementation.

    Methods:
    - append(value)        : add value at tail
    - prepend(value)       : add value at head
    - insert(index, value) : insert at index (0 = head). If index >= len -> append.
    - delete(value)        : delete first occurrence, return True if removed
    - find(value)          : return Node or None
    - get_at_index(i)      : return value at index or raise IndexError
    - to_list()            : return Python list snapshot
    - is_empty(), __len__()
    """
    def __init__(self, iterable: Optional[Iterable[Any]] = None):
        self.head: Optional[Node] = None
        self._size: int = 0
        if iterable:
            for item in iterable:
                self.append(item)

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def append(self, value: Any) -> None:
        """Append value at the end. O(n) without tail pointer."""
        new = Node(value)
        if not self.head:
            self.head = new
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new
        self._size += 1

    def prepend(self, value: Any) -> None:
        """Insert value at head. O(1)."""
        self.head = Node(value, self.head)
        self._size += 1

    def insert(self, index: int, value: Any) -> None:
        """
        Insert value at index. index=0 -> prepend.
        If index >= size -> append to tail.
        Negative indices are not supported (raises IndexError).
        """
        if index < 0:
            raise IndexError("Negative index not supported")
        if index == 0:
            self.prepend(value)
            return
        if index >= self._size:
            self.append(value)
            return
        prev = self.head
        for _ in range(index - 1):
            assert prev is not None
            prev = prev.next
        prev.next = Node(value, prev.next)
        self._size += 1

    def delete(self, value: Any) -> bool:
        """Delete first occurrence of value. Return True if removed, False otherwise."""
        prev = None
        cur = self.head
        while cur:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def find(self, value: Any) -> Optional[Node]:
        """Return the Node containing value or None if not found."""
        cur = self.head
        while cur:
            if cur.value == value:
                return cur
            cur = cur.next
        return None

    def get_at_index(self, index: int) -> Any:
        """Return value at index. Raise IndexError if out of range."""
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        cur = self.head
        for _ in range(index):
            assert cur is not None
            cur = cur.next
        assert cur is not None
        return cur.value

    def to_list(self) -> list:
        """Return a Python list copy of the linked list values."""
        out = []
        cur = self.head
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out

    def __iter__(self) -> Iterator[Any]:
        cur = self.head
        while cur:
            yield cur.value
            cur = cur.next

    def __repr__(self) -> str:
        return f"LinkedList({self.to_list()})"

