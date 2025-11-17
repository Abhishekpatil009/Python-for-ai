# --------------------------------------------
# PYTHON DATA STRUCTURES WITH EXAMPLES
# --------------------------------------------

# LIST (Dynamic array)
nums = [10, 20, 30]
nums.append(40)                # add element
nums.insert(1, 15)             # insert at index
nums.pop()                     # remove last element
print(nums)                    # [10, 15, 20, 30]

# TUPLE (Immutable)
t = (1, 2, 3)
print(t[0])                    # 1
print(len(t))                  # 3

# SET (Unique + unordered)
s = {1, 2, 3}
s.add(4)                       # add item
s.discard(2)                   # remove item safely
print(s)                       # {1, 3, 4}

# DICTIONARY (Key-value map)
person = {"name": "Abhi", "age": 22}
person["age"] = 23             # update value
print(person.get("name"))      # Abhi
print(person.keys())           # dict keys

# STACK (LIFO)
stack = []
stack.append(10)               # push
stack.append(20)
stack.pop()                    # pop → 20 removed
print(stack)                   # [10]

# QUEUE (FIFO)
from collections import deque
queue = deque([1, 2, 3])
queue.append(4)                # enqueue
queue.popleft()                # dequeue (removes 1)
print(queue)                   # deque([2, 3, 4])

# PRIORITY QUEUE (Min-Heap)
import heapq
heap = [5, 3, 8, 1]
heapq.heapify(heap)            # convert to heap
heapq.heappush(heap, 0)        # push
heapq.heappop(heap)            # pop lowest value
print(heap)                    # heap remains sorted structure

# ARRAY (Typed array)
import array
arr = array.array('i', [1, 2, 3, 4])
arr.append(5)                  # add element
print(arr)                     # array('i', [1,2,3,4,5])
