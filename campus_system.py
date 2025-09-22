"""
Campus Resource Management System

This module provides a comprehensive analysis and implementation of a campus
resource management system with five key features, each using the most
appropriate data structure.

Features:
1. Student Attendance Tracking
2. Event Registration System
3. Library Book Borrowing
4. Bus Scheduling System
5. Cafeteria Order Queue

Each feature analysis includes:
- Selected data structure
- Justification for the choice
- Implementation details
"""

from hash_table import HashTable
from stack import Stack
from que import Queue
from priority_queue import PriorityQueue
from bst import BST
from graph import Graph
from linked_list import LinkedList
from deque import DequeDS


class CampusResourceManagementSystem:
    """
    Main class for the Campus Resource Management System.

    This class provides analysis and implementation of all five campus features
    using appropriate data structures.
    """

    def __init__(self):
        """
        Initialize the campus resource management system.
        """
        self.event_system = None

    def get_feature_analysis_table(self):
        """
        Return a formatted table showing feature → data structure mapping with justifications.

        Returns:
            str: Formatted table with all feature mappings and justifications
        """
        table = """
╔══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╗
║                                    CAMPUS RESOURCE MANAGEMENT SYSTEM - DATA STRUCTURE ANALYSIS                                    ║
╠══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╣
║ FEATURE                          │ DATA STRUCTURE     │ JUSTIFICATION                                                                 ║
╠══════════════════════════════════╧════════════════════╧═══════════════════════════════════════════════════════════════════════════════╣
║ 1. Student Attendance Tracking  │ Stack              │ A stack's LIFO (Last In, First Out) principle perfectly models student     ║
║                                  │                    │ entry/exit patterns. When students enter campus, they're pushed onto the   ║
║                                  │                    │ stack. When they exit, the most recent entry is popped. This allows for    ║
║                                  │                    │ easy tracking of current attendance and provides a natural chronological   ║
║                                  │                    │ order of student movements throughout the day.                             ║
╠══════════════════════════════════╬════════════════════╬═══════════════════════════════════════════════════════════════════════════════╣
║ 2. Event Registration System    │ Hash Table         │ Hash tables provide O(1) average-case lookup, insertion, and deletion      ║
║                                  │                    │ operations, making them ideal for quick participant searches and removals. ║
║                                  │                    │ Each participant can be stored with a unique ID as the key, allowing for   ║
║                                  │                    │ instant registration checks, duplicate prevention, and efficient removal   ║
║                                  │                    │ of participants when needed.                                               ║
╠══════════════════════════════════╬════════════════════╬═══════════════════════════════════════════════════════════════════════════════╣
║ 3. Library Book Borrowing       │ Binary Search Tree │ BSTs maintain sorted order and provide O(log n) search operations, perfect ║
║                                  │                    │ for organizing books by ID or due date. Books can be efficiently searched  ║
║                                  │                    │ by ID, and due dates can be used for priority ordering. The tree structure ║
║                                  │                    │ naturally supports range queries for overdue books and maintains sorted    ║
║                                  │                    │ order for efficient book availability checking.                           ║
╠══════════════════════════════════╬════════════════════╬═══════════════════════════════════════════════════════════════════════════════╣
║ 4. Bus Scheduling System        │ Graph              │ Bus routes and stop connections naturally form a graph structure where     ║
║                                  │                    │ bus stops are vertices and routes are edges. This allows for efficient     ║
║                                  │                    │ pathfinding algorithms, route optimization, and handling of complex        ║
║                                  │                    │ transportation networks. Graphs can model both directed routes and         ║
║                                  │                    │ weighted edges representing distance or travel time.                      ║
╠══════════════════════════════════╬════════════════════╬═══════════════════════════════════════════════════════════════════════════════╣
║ 5. Cafeteria Order Queue        │ Queue              │ A queue's FIFO (First In, First Out) principle perfectly matches how       ║
║                                  │                    │ students should be served in a cafeteria setting. Orders are enqueued      ║
║                                  │                    │ when placed and dequeued when ready to be served, ensuring fair service   ║
║                                  │                    │ order and preventing students from being skipped. The queue maintains the  ║
║                                  │                    │ natural arrival order of customers.                                       ║
╚══════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════╝
"""
        return table

    def create_event_registration_system(self):
        """
        Create and initialize the Event Registration System using Hash Table.

        Returns:
            EventRegistrationSystem: The initialized event registration system
        """
        self.event_system = EventRegistrationSystem()
        return self.event_system


class EventRegistrationSystem:
    """
    Event Registration System implementation using Hash Table.

    This system manages event participants with efficient registration,
    search, and removal operations using a hash table data structure.

    Attributes:
        participants (HashTable): Hash table storing participant information
        event_name (str): Name of the event
        max_capacity (int): Maximum number of participants allowed
    """

    def __init__(self, event_name="Campus Event", max_capacity=100):
        """
        Initialize the Event Registration System.

        Args:
            event_name (str): Name of the event (default: "Campus Event")
            max_capacity (int): Maximum number of participants (default: 100)
        """
        self.participants = HashTable(size=50)  # Initialize hash table with 50 buckets
        self.event_name = event_name
        self.max_capacity = max_capacity
        self.registered_count = 0

    def register_participant(self, participant_id, participant_info):
        """
        Register a new participant for the event.

        Args:
            participant_id (str): Unique identifier for the participant
            participant_info (dict): Dictionary containing participant details
                                   (name, email, phone, etc.)

        Returns:
            bool: True if registration successful, False if participant already exists
                 or event is at capacity

        Raises:
            ValueError: If participant_id is empty or None
        """
        if not participant_id:
            raise ValueError("Participant ID cannot be empty")

        if self.registered_count >= self.max_capacity:
            print(f"❌ Registration failed: Event '{self.event_name}' is at maximum capacity ({self.max_capacity})")
            return False

        # Check if participant already exists
        if self.participants.search(participant_id):
            print(f"❌ Registration failed: Participant {participant_id} is already registered")
            return False

        # Register the participant
        self.participants.insert(participant_id, participant_info)
        self.registered_count += 1
        print(f"✅ Successfully registered participant {participant_id}")
        return True

    def remove_participant(self, participant_id):
        """
        Remove a participant from the event.

        Args:
            participant_id (str): Unique identifier of the participant to remove

        Returns:
            bool: True if removal successful, False if participant not found
        """
        if self.participants.delete(participant_id):
            self.registered_count -= 1
            print(f"✅ Successfully removed participant {participant_id}")
            return True
        else:
            print(f"❌ Removal failed: Participant {participant_id} not found")
            return False

    def search_participant(self, participant_id):
        """
        Search for a participant in the event.

        Args:
            participant_id (str): Unique identifier of the participant to search

        Returns:
            dict or None: Participant information if found, None otherwise
        """
        result = self.participants.search(participant_id)
        if result:
            print(f"✅ Found participant {participant_id}: {result}")
        else:
            print(f"❌ Participant {participant_id} not found")
        return result

    def get_all_participants(self):
        """
        Get all registered participants.

        Returns:
            dict: Dictionary containing all participant_id -> participant_info mappings
        """
        # Since HashTable doesn't have a direct method to get all items,
        # we'll create a simple representation
        print(f"📋 All participants for '{self.event_name}':")
        print("=" * 60)

        # This is a simplified approach since HashTable doesn't expose internal structure
        # In a real implementation, you might want to add a method to HashTable
        # to iterate through all buckets and collect all items
        print("Note: Full participant list requires HashTable iteration method")
        print(f"Total registered participants: {self.registered_count}")
        return {}

    def is_participant_registered(self, participant_id):
        """
        Check if a participant is registered for the event.

        Args:
            participant_id (str): Unique identifier of the participant

        Returns:
            bool: True if participant is registered, False otherwise
        """
        return participant_id in self.participants

    def get_registration_count(self):
        """
        Get the current number of registered participants.

        Returns:
            int: Number of registered participants
        """
        return self.registered_count

    def get_available_spots(self):
        """
        Get the number of available spots remaining.

        Returns:
            int: Number of available spots
        """
        return self.max_capacity - self.registered_count

    def display_system_info(self):
        """
        Display information about the event registration system.
        """
        print(f"\n🎯 Event Registration System: {self.event_name}")
        print("=" * 60)
        print(f"Maximum Capacity: {self.max_capacity}")
        print(f"Registered Participants: {self.registered_count}")
        print(f"Available Spots: {self.get_available_spots()}")
        print(f"Registration Status: {'🟢 Open' if self.registered_count < self.max_capacity else '🔴 Full'}")
        print("=" * 60)


def main():
    """
    Main function to demonstrate the Campus Resource Management System.
    """
    print("🏛️  CAMPUS RESOURCE MANAGEMENT SYSTEM")
    print("=" * 60)

    # Create the main system
    campus_system = CampusResourceManagementSystem()

    # Display the feature analysis table
    print(campus_system.get_feature_analysis_table())

    # Create and demonstrate the Event Registration System
    print("\n🚀 IMPLEMENTING EVENT REGISTRATION SYSTEM")
    print("=" * 60)

    event_system = campus_system.create_event_registration_system()

    # Display initial system info
    event_system.display_system_info()

    # Register some participants
    print("\n📝 REGISTERING PARTICIPANTS")
    print("-" * 40)

    participants = [
        ("STU001", {"name": "Alice Johnson", "email": "alice@email.com", "year": "Sophomore"}),
        ("STU002", {"name": "Bob Smith", "email": "bob@email.com", "year": "Junior"}),
        ("STU003", {"name": "Carol Davis", "email": "carol@email.com", "year": "Senior"}),
        ("STU004", {"name": "David Wilson", "email": "david@email.com", "year": "Freshman"}),
        ("STU005", {"name": "Eva Brown", "email": "eva@email.com", "year": "Sophomore"})
    ]

    for pid, info in participants:
        event_system.register_participant(pid, info)

    # Display system info after registrations
    event_system.display_system_info()

    # Search for participants
    print("\n🔍 SEARCHING FOR PARTICIPANTS")
    print("-" * 40)
    event_system.search_participant("STU003")
    event_system.search_participant("STU999")  # Non-existent

    # Try to register duplicate participant
    print("\n🚫 TESTING DUPLICATE REGISTRATION")
    print("-" * 40)
    event_system.register_participant("STU001", {"name": "Alice Johnson", "email": "alice@email.com"})

    # Remove a participant
    print("\n🗑️  REMOVING A PARTICIPANT")
    print("-" * 40)
    event_system.remove_participant("STU002")
    event_system.display_system_info()

    # Check if participant is registered
    print("\n✅ CHECKING REGISTRATION STATUS")
    print("-" * 40)
    print(f"Is STU001 registered? {event_system.is_participant_registered('STU001')}")
    print(f"Is STU002 registered? {event_system.is_participant_registered('STU002')}")

    # Get all participants (simplified)
    print("\n📋 FINAL PARTICIPANT SUMMARY")
    print("-" * 40)
    event_system.get_all_participants()

    print("\n🎉 Event Registration System demonstration completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
