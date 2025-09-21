# tests/test_linked_list.py
import pytest
from linked_list import LinkedList


def test_init_and_append():
    ll = LinkedList()
    assert len(ll) == 0
    ll.append(1)
    ll.append(2)
    assert ll.to_list() == [1, 2]
    assert len(ll) == 2


def test_prepend_and_insert():
    ll = LinkedList([1, 3])
    ll.prepend(0)
    ll.insert(2, 2)      # insert between 1 and 3
    assert ll.to_list() == [0, 1, 2, 3]


def test_insert_out_of_bounds_appends():
    ll = LinkedList([1])
    ll.insert(10, 2)     # index >= size -> append
    assert ll.to_list() == [1, 2]


def test_negative_insert_raises():
    ll = LinkedList()
    with pytest.raises(IndexError):
        ll.insert(-1, 5)


def test_delete_cases():
    ll = LinkedList([1, 2, 3, 2])
    assert ll.delete(2) is True   # deletes first 2
    assert ll.to_list() == [1, 3, 2]
    assert ll.delete(5) is False  # not present
    assert ll.delete(1) is True
    assert ll.to_list() == [3, 2]


def test_get_and_find():
    ll = LinkedList([10, 20, 30])
    assert ll.get_at_index(0) == 10
    assert ll.get_at_index(2) == 30
    with pytest.raises(IndexError):
        ll.get_at_index(3)
    assert ll.find(20) is not None
    assert ll.find(99) is None


def test_iter_and_length():
    items = [1, 2, 3]
    ll = LinkedList(items)
    assert list(iter(ll)) == items
    assert not ll.is_empty()
    assert len(ll) == 3

