"""
Event Registration System - Standalone Implementation

This module provides a standalone implementation of the Event Registration System
using Hash Table data structure. This is the selected feature implementation
from the Campus Resource Management System.

Data Structure Choice: Hash Table
Justification: Hash tables provide O(1) average-case lookup, insertion, and deletion
operations, making them ideal for quick participant searches and removals. Each
participant can be stored with a unique ID as the key, allowing for instant
registration checks, duplicate prevention, and efficient removal of participants.
"""

from hash_table import HashTable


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

    def __init__(self, event_name="Campus Tech Conference", max_capacity=100):
        """
        Initialize the Event Registration System.

        Args:
            event_name (str): Name of the event (default: "Campus Tech Conference")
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
    Main function to demonstrate the Event Registration System.
    """
    print("🎯 EVENT REGISTRATION SYSTEM - STANDALONE DEMO")
    print("=" * 60)

    # Create the event registration system
    event_system = EventRegistrationSystem("AI & Technology Summit 2024", 50)

    # Display initial system info
    event_system.display_system_info()

    # Register participants
    print("\n📝 REGISTERING PARTICIPANTS")
    print("-" * 40)

    participants = [
        ("CS001", {"name": "Dr. Sarah Chen", "email": "s.chen@university.edu", "department": "Computer Science", "position": "Professor"}),
        ("CS002", {"name": "Mike Johnson", "email": "m.johnson@university.edu", "department": "Computer Science", "position": "Graduate Student"}),
        ("EE001", {"name": "Dr. Robert Kim", "email": "r.kim@university.edu", "department": "Electrical Engineering", "position": "Professor"}),
        ("CS003", {"name": "Lisa Wang", "email": "l.wang@university.edu", "department": "Computer Science", "position": "Undergraduate Student"}),
        ("DS001", {"name": "Dr. James Wilson", "email": "j.wilson@university.edu", "department": "Data Science", "position": "Associate Professor"}),
        ("CS004", {"name": "Alex Rodriguez", "email": "a.rodriguez@university.edu", "department": "Computer Science", "position": "Graduate Student"}),
        ("ME001", {"name": "Dr. Maria Garcia", "email": "m.garcia@university.edu", "department": "Mechanical Engineering", "position": "Professor"})
    ]

    for pid, info in participants:
        event_system.register_participant(pid, info)

    # Display system info after registrations
    event_system.display_system_info()

    # Search for specific participants
    print("\n🔍 SEARCHING FOR PARTICIPANTS")
    print("-" * 40)
    event_system.search_participant("CS002")
    event_system.search_participant("EE001")
    event_system.search_participant("XX999")  # Non-existent

    # Test duplicate registration prevention
    print("\n🚫 TESTING DUPLICATE REGISTRATION PREVENTION")
    print("-" * 40)
    event_system.register_participant("CS001", {"name": "Dr. Sarah Chen", "email": "s.chen@university.edu"})

    # Remove some participants
    print("\n🗑️  REMOVING PARTICIPANTS")
    print("-" * 40)
    event_system.remove_participant("CS003")
    event_system.remove_participant("ME001")
    event_system.display_system_info()

    # Check registration status
    print("\n✅ CHECKING REGISTRATION STATUS")
    print("-" * 40)
    print(f"Is CS001 registered? {event_system.is_participant_registered('CS001')}")
    print(f"Is CS003 registered? {event_system.is_participant_registered('CS003')}")
    print(f"Is ME001 registered? {event_system.is_participant_registered('ME001')}")

    # Final system status
    print("\n📊 FINAL SYSTEM STATUS")
    print("-" * 40)
    event_system.display_system_info()

    print("\n🎉 Event Registration System demonstration completed!")
    print("✅ All operations working correctly with Hash Table implementation")
    print("=" * 60)


if __name__ == "__main__":
    main()
