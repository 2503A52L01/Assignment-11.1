from collections import deque


class DequeDS:
    """
    A double-ended queue (deque) implementation using Python's collections.deque.

    This implementation provides efficient insertion and removal operations
    from both ends of the queue. The deque follows the principle where elements
    can be added or removed from both the front (left) and back (right) ends.

    Attributes:
        _deque (collections.deque): Internal deque to store elements
    """

    def __init__(self):
        """
        Initialize an empty double-ended queue.

        Creates a new deque instance with no elements.
        """
        self._deque = deque()

    def append_left(self, item):
        """
        Add an element to the front (left end) of the deque.

        Args:
            item: The element to be added to the front of the deque

        Returns:
            None
        """
        self._deque.appendleft(item)

    def append_right(self, item):
        """
        Add an element to the back (right end) of the deque.

        Args:
            item: The element to be added to the back of the deque

        Returns:
            None
        """
        self._deque.append(item)

    def pop_left(self):
        """
        Remove and return the element from the front (left end) of the deque.

        Returns:
            The element from the front of the deque

        Raises:
            IndexError: If the deque is empty
        """
        if self.is_empty():
            raise IndexError("pop_left from empty deque")
        return self._deque.popleft()

    def pop_right(self):
        """
        Remove and return the element from the back (right end) of the deque.

        Returns:
            The element from the back of the deque

        Raises:
            IndexError: If the deque is empty
        """
        if self.is_empty():
            raise IndexError("pop_right from empty deque")
        return self._deque.pop()

    def peek_left(self):
        """
        Return the element from the front (left end) of the deque without removing it.

        Returns:
            The element from the front of the deque

        Raises:
            IndexError: If the deque is empty
        """
        if self.is_empty():
            raise IndexError("peek_left from empty deque")
        return self._deque[0]

    def peek_right(self):
        """
        Return the element from the back (right end) of the deque without removing it.

        Returns:
            The element from the back of the deque

        Raises:
            IndexError: If the deque is empty
        """
        if self.is_empty():
            raise IndexError("peek_right from empty deque")
        return self._deque[-1]

    def is_empty(self):
        """
        Check if the deque is empty.

        Returns:
            bool: True if the deque is empty, False otherwise
        """
        return len(self._deque) == 0

    def size(self):
        """
        Return the number of elements in the deque.

        Returns:
            int: The number of elements in the deque
        """
        return len(self._deque)

    def clear(self):
        """
        Remove all elements from the deque.

        Returns:
            None
        """
        self._deque.clear()

    def __str__(self):
        """
        Return a string representation of the deque.

        Returns:
            str: String representation of the deque
        """
        return f"DequeDS({list(self._deque)})"

    def __repr__(self):
        """
        Return a detailed string representation of the deque.

        Returns:
            str: Detailed string representation of the deque
        """
        return f"DequeDS(deque={list(self._deque)})"


# Example usage
if __name__ == "__main__":
    # Create a new deque
    deq = DequeDS()

    # Test is_empty
    print(f"Is deque empty? {deq.is_empty()}")  # Should print: True

    # Test append operations
    deq.append_left(1)   # Add to front
    deq.append_right(2)  # Add to back
    deq.append_left(0)   # Add to front
    deq.append_right(3)  # Add to back
    print(f"Deque after appends: {deq}")  # Should print: DequeDS([0, 1, 2, 3])

    # Test peek operations
    print(f"Front element (peek_left): {deq.peek_left()}")   # Should print: 0
    print(f"Back element (peek_right): {deq.peek_right()}")  # Should print: 3

    # Test size
    print(f"Deque size: {deq.size()}")  # Should print: 4

    # Test pop operations
    left_item = deq.pop_left()
    print(f"Popped from left: {left_item}")  # Should print: 0
    print(f"Deque after pop_left: {deq}")    # Should print: DequeDS([1, 2, 3])

    right_item = deq.pop_right()
    print(f"Popped from right: {right_item}")  # Should print: 3
    print(f"Deque after pop_right: {deq}")     # Should print: DequeDS([1, 2])

    # Test is_empty again
    print(f"Is deque empty? {deq.is_empty()}")  # Should print: False

    # Continue testing
    left_item = deq.pop_left()
    print(f"Popped from left: {left_item}")  # Should print: 1
    right_item = deq.pop_right()
    print(f"Popped from right: {right_item}")  # Should print: 2
    print(f"Deque after pops: {deq}")          # Should print: DequeDS([])

    # Test is_empty on empty deque
    print(f"Is deque empty? {deq.is_empty()}")  # Should print: True

    # Test error cases
    try:
        deq.pop_left()
    except IndexError as e:
        print(f"Expected error when popping from empty deque: {e}")

    try:
        deq.peek_left()
    except IndexError as e:
        print(f"Expected error when peeking from empty deque: {e}")

    # Test clear
    deq.append_left(10)
    deq.append_right(20)
    print(f"Deque before clear: {deq}")
    deq.clear()
    print(f"Deque after clear: {deq}")
    print(f"Is deque empty after clear? {deq.is_empty()}")  # Should print: True
