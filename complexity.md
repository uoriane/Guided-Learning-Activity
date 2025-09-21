# Complexity analysis — Singly Linked List

Assume n = number of nodes.

| Operation               | Average | Worst-case | Notes |
|------------------------:|:------:|:----------:|:----- |
| append(value)           | O(n)   | O(n)       | Without tail pointer. Make O(1) if you maintain `tail`. |
| prepend(value)          | O(1)   | O(1)       | Insert at head. |
| insert(index, value)    | O(n)   | O(n)       | Need to traverse to index-1 in general. |
| delete(value)           | O(n)   | O(n)       | Search for value; deletion is O(1) once node found. |
| find(value)             | O(n)   | O(n)       | Linear search. |
| get_at_index(i)         | O(n)   | O(n)       | Need to traverse from head. |
| to_list()               | O(n)   | O(n)       | Convert all nodes to Python list. |
| len()                   | O(1)   | O(1)       | We maintain `_size`. |

