import heapq

class PriorityQueue:
    """
    A priority queue implementation using Python's heapq module.

    This priority queue follows the principle where lower priority numbers
    indicate higher priority (e.g., priority 1 is higher than priority 5).

    Attributes:
        _heap (list): Internal heap to store (priority, item) tuples
        _index (int): Counter to maintain insertion order for equal priorities
    """

    def __init__(self):
        """
        Initialize an empty priority queue.

        Creates a new priority queue instance with no elements.
        """
        self._heap = []
        self._index = 0

    def enqueue(self, priority, item):
        """
        Add an element to the priority queue with a given priority.

        Args:
            priority (int): The priority of the item (lower number = higher priority)
            item: The element to be added to the priority queue

        Returns:
            None
        """
        # Use negative priority for max-heap behavior (since heapq is min-heap)
        # Add index to ensure FIFO order for items with same priority
        heapq.heappush(self._heap, (-priority, self._index, item))
        self._index += 1

    def dequeue(self):
        """
        Remove and return the highest priority element from the queue.

        Returns:
            The highest priority element from the queue

        Raises:
            IndexError: If the priority queue is empty
        """
        if self.is_empty():
            raise IndexError("dequeue from empty priority queue")
        # Remove and return the item (ignore the negative priority and index)
        return heapq.heappop(self._heap)[2]

    def peek(self):
        """
        Return the highest priority element from the queue without removing it.

        Returns:
            The highest priority element from the queue

        Raises:
            IndexError: If the priority queue is empty
        """
        if self.is_empty():
            raise IndexError("peek from empty priority queue")
        # Return the item (ignore the negative priority and index)
        return self._heap[0][2]

    def is_empty(self):
        """
        Check if the priority queue is empty.

        Returns:
            bool: True if the priority queue is empty, False otherwise
        """
        return len(self._heap) == 0

    def size(self):
        """
        Return the number of elements in the priority queue.

        Returns:
            int: The number of elements in the priority queue
        """
        return len(self._heap)

    def display(self):
        """
        Display the current state of the priority queue.

        Shows all items in priority order (highest to lowest priority).

        Returns:
            str: String representation of the priority queue
        """
        if self.is_empty():
            return "PriorityQueue: []"

        # Create a copy of the heap to avoid modifying the original
        temp_heap = self._heap.copy()
        items = []
        while temp_heap:
            # Get item (ignore negative priority and index)
            item = heapq.heappop(temp_heap)[2]
            items.append(item)

        return f"PriorityQueue: {items} (highest priority first)"

    def __str__(self):
        """
        Return a string representation of the priority queue.

        Returns:
            str: String representation of the priority queue
        """
        return self.display()

    def __repr__(self):
        """
        Return a detailed string representation of the priority queue.

        Returns:
            str: Detailed string representation of the priority queue
        """
        return f"PriorityQueue(heap={self._heap})"


# Example usage
if __name__ == "__main__":
    # Create a new priority queue
    pq = PriorityQueue()

    # Test is_empty
    print(f"Is priority queue empty? {pq.is_empty()}")  # Should print: True

    # Test enqueue with different priorities
    pq.enqueue(3, "Low priority task")
    pq.enqueue(1, "High priority task")
    pq.enqueue(2, "Medium priority task")
    pq.enqueue(1, "Another high priority task")  # Same priority as first high priority
    print(f"Priority queue after enqueuing: {pq}")

    # Test peek
    print(f"Highest priority item (peek): {pq.peek()}")

    # Test size
    print(f"Priority queue size: {pq.size()}")  # Should print: 4

    # Test dequeue
    dequeued_item = pq.dequeue()
    print(f"Dequeued item: {dequeued_item}")
    print(f"Priority queue after dequeue: {pq}")

    # Continue dequeuing
    dequeued_item = pq.dequeue()
    print(f"Dequeued item: {dequeued_item}")
    print(f"Priority queue after dequeue: {pq}")

    dequeued_item = pq.dequeue()
    print(f"Dequeued item: {dequeued_item}")
    print(f"Priority queue after dequeue: {pq}")

    dequeued_item = pq.dequeue()
    print(f"Dequeued item: {dequeued_item}")
    print(f"Priority queue after dequeue: {pq}")

    # Test is_empty on empty queue
    print(f"Is priority queue empty? {pq.is_empty()}")  # Should print: True

    # Test with more complex example
    print("\n--- More complex example ---")
    pq2 = PriorityQueue()
    pq2.enqueue(5, "Task E")
    pq2.enqueue(1, "Task A")
    pq2.enqueue(3, "Task C")
    pq2.enqueue(2, "Task B")
    pq2.enqueue(4, "Task D")
    print(f"Complex priority queue: {pq2}")

    # Dequeue all items to show priority order
    print("Dequeuing all items (should be in priority order: A, B, C, D, E)")
    while not pq2.is_empty():
        item = pq2.dequeue()
        print(f"Dequeued: {item}")
