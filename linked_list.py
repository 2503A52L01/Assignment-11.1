class Node:
    """
    A node in a singly linked list.

    Each node contains data and a reference to the next node in the list.

    Attributes:
        data: The data stored in the node
        next_node (Node): Reference to the next node in the linked list
    """

    def __init__(self, data):
        """
        Initialize a new node with the given data.

        Args:
            data: The data to be stored in the node
        """
        self.data = data
        self.next_node = None


class LinkedList:
    """
    A singly linked list implementation.

    This implementation provides basic operations for a singly linked list
    including insertion and display functionality.

    Attributes:
        head (Node): Reference to the first node in the linked list
    """

    def __init__(self):
        """
        Initialize an empty linked list.

        Creates a new linked list instance with no nodes.
        """
        self.head = None

    def insert(self, data):
        """
        Insert a new node with the given data at the end of the linked list.

        Args:
            data: The data to be stored in the new node

        Returns:
            None
        """
        new_node = Node(data)

        # If the linked list is empty, make the new node the head
        if self.head is None:
            self.head = new_node
            return

        # Traverse to the end of the list and add the new node
        current = self.head
        while current.next_node is not None:
            current = current.next_node

        current.next_node = new_node

    def display(self):
        """
        Display all elements in the linked list.

        Prints each element in the linked list separated by ' -> '.
        If the list is empty, prints 'Empty List'.

        Returns:
            None
        """
        if self.head is None:
            print("Empty List")
            return

        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next_node
        print("None")

    def is_empty(self):
        """
        Check if the linked list is empty.

        Returns:
            bool: True if the linked list is empty, False otherwise
        """
        return self.head is None

    def size(self):
        """
        Return the number of elements in the linked list.

        Returns:
            int: The number of elements in the linked list
        """
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next_node
        return count

    def peek(self):
        """
        Return the data of the first element without removing it.

        Returns:
            The data of the first element in the linked list

        Raises:
            IndexError: If the linked list is empty
        """
        if self.is_empty():
            raise IndexError("peek from empty linked list")
        return self.head.data

    def __str__(self):
        """
        Return a string representation of the linked list.

        Returns:
            str: String representation of the linked list
        """
        if self.is_empty():
            return "LinkedList([])"

        elements = []
        current = self.head
        while current is not None:
            elements.append(current.data)
            current = current.next_node
        return f"LinkedList({elements})"

    def __repr__(self):
        """
        Return a detailed string representation of the linked list.

        Returns:
            str: Detailed string representation of the linked list
        """
        return self.__str__()


# Example usage
if __name__ == "__main__":
    # Create a new linked list
    linked_list = LinkedList()

    # Test is_empty
    print(f"Is linked list empty? {linked_list.is_empty()}")  # Should print: True

    # Test insert
    linked_list.insert(1)
    linked_list.insert(2)
    linked_list.insert(3)
    print("Linked list after inserting 1, 2, 3:")
    linked_list.display()  # Should print: 1 -> 2 -> 3 -> None

    # Test peek
    print(f"First element (peek): {linked_list.peek()}")  # Should print: 1

    # Test size
    print(f"Linked list size: {linked_list.size()}")  # Should print: 3

    # Test display
    print("Current linked list:")
    linked_list.display()

    # Test is_empty again
    print(f"Is linked list empty? {linked_list.is_empty()}")  # Should print: False

    # Test string representation
    print(f"String representation: {linked_list}")

    # Create empty linked list to test empty case
    empty_list = LinkedList()
    print("Empty linked list:")
    empty_list.display()  # Should print: Empty List
    print(f"Empty list string: {empty_list}")
