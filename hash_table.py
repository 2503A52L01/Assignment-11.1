from linked_list import LinkedList


class HashTable:
    """
    A hash table implementation using chaining for collision handling.

    This implementation uses separate chaining where each bucket contains
    a linked list to handle collisions. The hash table provides basic
    operations: insert, search, and delete.

    Attributes:
        size (int): The number of buckets in the hash table
        table (list): Array of LinkedList objects representing buckets
    """

    def __init__(self, size=10):
        """
        Initialize a new hash table with the specified size.

        Args:
            size (int): The number of buckets in the hash table (default: 10)
        """
        self.size = size
        self.table = [LinkedList() for _ in range(size)]

    def _hash_function(self, key):
        """
        Simple hash function that converts key to an index.

        This implementation uses Python's built-in hash function and
        modulo operation to ensure the index is within table bounds.

        Args:
            key: The key to be hashed

        Returns:
            int: The index in the table where the key-value pair should be stored
        """
        return hash(key) % self.size

    def insert(self, key, value):
        """
        Insert a key-value pair into the hash table.

        If the key already exists, the value will be updated.
        Uses chaining to handle collisions by storing multiple
        key-value pairs in the same bucket.

        Args:
            key: The key to be inserted
            value: The value associated with the key

        Returns:
            None
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Check if key already exists and update value
        current = bucket.head
        while current is not None:
            if current.data[0] == key:  # current.data is (key, value) tuple
                current.data = (key, value)
                return
            current = current.next_node

        # Key doesn't exist, insert new key-value pair
        bucket.insert((key, value))

    def search(self, key):
        """
        Search for a key in the hash table and return its value.

        Args:
            key: The key to search for

        Returns:
            The value associated with the key if found, None otherwise
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Traverse the linked list in the bucket
        current = bucket.head
        while current is not None:
            if current.data[0] == key:  # current.data is (key, value) tuple
                return current.data[1]  # Return the value
            current = current.next_node

        return None  # Key not found

    def delete(self, key):
        """
        Delete a key-value pair from the hash table.

        Args:
            key: The key to be deleted

        Returns:
            bool: True if the key was found and deleted, False otherwise
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Traverse the linked list to find the key
        current = bucket.head
        previous = None

        while current is not None:
            if current.data[0] == key:  # current.data is (key, value) tuple
                if previous is None:
                    # Key is at the head of the list
                    bucket.head = current.next_node
                else:
                    # Key is in the middle or end of the list
                    previous.next_node = current.next_node
                return True  # Key found and deleted

            previous = current
            current = current.next_node

        return False  # Key not found

    def display(self):
        """
        Display the contents of the hash table.

        Shows each bucket and its contents. Empty buckets are shown as empty.

        Returns:
            None
        """
        print("Hash Table Contents:")
        print("=" * 50)
        for i in range(self.size):
            print(f"Bucket {i}: ", end="")
            if self.table[i].is_empty():
                print("Empty")
            else:
                current = self.table[i].head
                while current is not None:
                    print(f"({current.data[0]}: {current.data[1]})", end="")
                    if current.next_node is not None:
                        print(" -> ", end="")
                    current = current.next_node
                print()
        print("=" * 50)

    def __len__(self):
        """
        Return the number of key-value pairs in the hash table.

        Returns:
            int: The total number of elements in the hash table
        """
        total_elements = 0
        for bucket in self.table:
            total_elements += bucket.size()
        return total_elements

    def __contains__(self, key):
        """
        Check if a key exists in the hash table.

        Args:
            key: The key to check for

        Returns:
            bool: True if the key exists, False otherwise
        """
        return self.search(key) is not None

    def __str__(self):
        """
        Return a string representation of the hash table.

        Returns:
            str: String representation of the hash table
        """
        if len(self) == 0:
            return "HashTable({})"

        elements = []
        for bucket in self.table:
            current = bucket.head
            while current is not None:
                elements.append(f"{current.data[0]}: {current.data[1]}")
                current = current.next_node

        return f"HashTable({{{', '.join(elements)}}})"


# Example usage and testing
if __name__ == "__main__":
    # Create a new hash table
    hash_table = HashTable(size=5)

    # Test insert
    print("Testing insert operations:")
    hash_table.insert("apple", 5)
    hash_table.insert("banana", 3)
    hash_table.insert("cherry", 8)
    hash_table.insert("date", 2)
    hash_table.insert("elderberry", 12)

    # Test collision handling (these should go to the same bucket)
    hash_table.insert("abc", 1)
    hash_table.insert("def", 4)

    print(f"Hash table size: {len(hash_table)}")
    hash_table.display()

    # Test search
    print("\nTesting search operations:")
    print(f"Search 'apple': {hash_table.search('apple')}")
    print(f"Search 'banana': {hash_table.search('banana')}")
    print(f"Search 'grape': {hash_table.search('grape')}")  # Should return None

    # Test contains
    print(f"\nContains 'cherry': {hash_table.__contains__('cherry')}")
    print(f"Contains 'fig': {'fig' in hash_table}")

    # Test update (insert existing key)
    print("\nTesting update operation:")
    print(f"Before update - 'apple': {hash_table.search('apple')}")
    hash_table.insert("apple", 10)  # Update existing key
    print(f"After update - 'apple': {hash_table.search('apple')}")

    # Test delete
    print("\nTesting delete operations:")
    print(f"Delete 'banana': {hash_table.delete('banana')}")
    print(f"Delete 'fig': {hash_table.delete('fig')}")  # Should return False
    print(f"Hash table size after deletions: {len(hash_table)}")
    hash_table.display()

    # Test string representation
    print(f"\nString representation: {hash_table}")

    # Test empty hash table
    empty_ht = HashTable()
    print(f"\nEmpty hash table: {empty_ht}")
    print(f"Empty hash table size: {len(empty_ht)}")
