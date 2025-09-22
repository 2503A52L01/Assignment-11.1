class Node:
    """
    A node in a Binary Search Tree (BST).

    Each node contains data and references to left and right child nodes.
    In a BST, all nodes in the left subtree have values less than the current node,
    and all nodes in the right subtree have values greater than the current node.

    Attributes:
        data: The data stored in the node
        left (Node): Reference to the left child node
        right (Node): Reference to the right child node
    """

    def __init__(self, data):
        """
        Initialize a new node with the given data.

        Args:
            data: The data to be stored in the node
        """
        self.data = data
        self.left = None
        self.right = None


class BST:
    """
    A Binary Search Tree (BST) implementation.

    This implementation provides basic operations for a BST including
    recursive insertion and in-order traversal functionality.

    Attributes:
        root (Node): Reference to the root node of the BST
    """

    def __init__(self):
        """
        Initialize an empty BST.

        Creates a new BST instance with no nodes.
        """
        self.root = None

    def insert(self, data):
        """
        Insert a new node with the given data into the BST recursively.

        Args:
            data: The data to be stored in the new node

        Returns:
            None
        """
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        """
        Helper method to recursively insert a new node into the BST.

        Args:
            node (Node): The current node being examined
            data: The data to be inserted

        Returns:
            None
        """
        if data < node.data:
            if node.left is None:
                node.left = Node(data)
            else:
                self._insert_recursive(node.left, data)
        elif data > node.data:
            if node.right is None:
                node.right = Node(data)
            else:
                self._insert_recursive(node.right, data)
        # If data == node.data, we don't insert duplicates

    def in_order_traversal(self):
        """
        Perform in-order traversal of the BST and return the elements as a list.

        In-order traversal visits nodes in the order: left subtree, root, right subtree.
        This results in a sorted list for a BST.

        Returns:
            list: A list containing all elements in sorted order
        """
        result = []
        self._in_order_recursive(self.root, result)
        return result

    def _in_order_recursive(self, node, result):
        """
        Helper method to recursively perform in-order traversal.

        Args:
            node (Node): The current node being examined
            result (list): The list to store traversal results

        Returns:
            None
        """
        if node is not None:
            self._in_order_recursive(node.left, result)
            result.append(node.data)
            self._in_order_recursive(node.right, result)

    def is_empty(self):
        """
        Check if the BST is empty.

        Returns:
            bool: True if the BST is empty, False otherwise
        """
        return self.root is None

    def search(self, data):
        """
        Search for a value in the BST.

        Args:
            data: The value to search for

        Returns:
            bool: True if the value is found, False otherwise
        """
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        """
        Helper method to recursively search for a value in the BST.

        Args:
            node (Node): The current node being examined
            data: The value to search for

        Returns:
            bool: True if the value is found, False otherwise
        """
        if node is None:
            return False
        if data == node.data:
            return True
        elif data < node.data:
            return self._search_recursive(node.left, data)
        else:
            return self._search_recursive(node.right, data)

    def find_min(self):
        """
        Find the minimum value in the BST.

        Returns:
            The minimum value in the BST

        Raises:
            ValueError: If the BST is empty
        """
        if self.is_empty():
            raise ValueError("find_min from empty BST")
        return self._find_min_recursive(self.root)

    def _find_min_recursive(self, node):
        """
        Helper method to recursively find the minimum value.

        Args:
            node (Node): The current node being examined

        Returns:
            The minimum value in the subtree
        """
        if node.left is None:
            return node.data
        return self._find_min_recursive(node.left)

    def find_max(self):
        """
        Find the maximum value in the BST.

        Returns:
            The maximum value in the BST

        Raises:
            ValueError: If the BST is empty
        """
        if self.is_empty():
            raise ValueError("find_max from empty BST")
        return self._find_max_recursive(self.root)

    def _find_max_recursive(self, node):
        """
        Helper method to recursively find the maximum value.

        Args:
            node (Node): The current node being examined

        Returns:
            The maximum value in the subtree
        """
        if node.right is None:
            return node.data
        return self._find_max_recursive(node.right)

    def __str__(self):
        """
        Return a string representation of the BST.

        Returns:
            str: String representation of the BST
        """
        if self.is_empty():
            return "BST([])"

        elements = self.in_order_traversal()
        return f"BST({elements})"

    def __repr__(self):
        """
        Return a detailed string representation of the BST.

        Returns:
            str: Detailed string representation of the BST
        """
        return self.__str__()


# Example usage
if __name__ == "__main__":
    # Create a new BST
    bst = BST()

    # Test is_empty
    print(f"Is BST empty? {bst.is_empty()}")  # Should print: True

    # Test insert
    bst.insert(50)
    bst.insert(30)
    bst.insert(70)
    bst.insert(20)
    bst.insert(40)
    bst.insert(60)
    bst.insert(80)
    print(f"BST after inserting 50, 30, 70, 20, 40, 60, 80: {bst}")

    # Test in_order_traversal
    print(f"In-order traversal: {bst.in_order_traversal()}")  # Should print: [20, 30, 40, 50, 60, 70, 80]

    # Test search
    print(f"Search for 40: {bst.search(40)}")  # Should print: True
    print(f"Search for 100: {bst.search(100)}")  # Should print: False

    # Test find_min and find_max
    print(f"Minimum value: {bst.find_min()}")  # Should print: 20
    print(f"Maximum value: {bst.find_max()}")  # Should print: 80

    # Test is_empty again
    print(f"Is BST empty? {bst.is_empty()}")  # Should print: False

    # Test string representation
    print(f"String representation: {bst}")

    # Create empty BST to test empty case
    empty_bst = BST()
    print(f"Empty BST: {empty_bst}")
    print(f"Empty BST is_empty: {empty_bst.is_empty()}")  # Should print: True
