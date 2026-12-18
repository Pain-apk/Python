# Linked list is a form of sequential data structure that does not have to be stored in order
# A linked list is made up of independent nodes that can contain any type of data
# Each node has a reference to the next node in the link, forming a chain of nodes

# Define the Node class - represents a single element in the linked list
class Node:
    """A node in the linked list"""
    # Constructor to initialize a node with data and next pointer
    def __init__(self, data):
        # Store the data value in this node
        self.data = data
        # Initialize the next pointer to None (no node following this one yet)
        self.next = None 


# Define the LinkedList class - manages the entire linked list structure
class LinkedList:
    """A singly linked list implementation"""
    # Constructor to initialize an empty linked list
    def __init__(self):
        # Set head to None - represents the start/first node of the list
        self.head = None
        # Set tail to None - represents the end/last node of the list (can help with add_at_end operations)
        self.tail = None
    
    # Method to add a new node at the beginning of the linked list
    def add_at_beginning(self, data):
        """Add a node at the beginning of the list"""
        # Create a new node with the provided data
        new_node = Node(data)
        # Point the new node's next to the current head (preserves the rest of the list)
        new_node.next = self.head
        # Update head to point to the new node (new node is now the first node)
        self.head = new_node
    
    # Method to add a new node at the end of the linked list
    def add_at_end(self, data):
        """Add a node at the end of the list"""
        # Create a new node with the provided data
        new_node = Node(data)
        # Check if the list is empty (head is None)
        if not self.head:
            # If empty, set the new node as the head (first node)
            self.head = new_node
            # Exit the function since we're done
            return
        
        # Start from the head node to traverse the list
        current = self.head
        # Traverse to the last node - loop continues while current.next is not None
        while current.next:
            # Move to the next node
            current = current.next
        # When loop ends, current is the last node - attach the new node to it
        current.next = new_node
    
    # Method to add a new node at a specific position in the linked list
    def add_at_position(self, data, position):
        """Add a node at a specific position (0-indexed)"""
        # Check if position is 0 (add at beginning)
        if position == 0:
            # Call add_at_beginning method to handle adding at the start
            self.add_at_beginning(data)
            # Exit the function since we're done
            return
        
        # Create a new node with the provided data
        new_node = Node(data)
        # Start from the head node
        current = self.head
        # Initialize counter to track current position
        count = 0
        
        # Traverse the list until we reach position-1 (the node before insertion point)
        while current and count < position - 1:
            # Move to the next node
            current = current.next
            # Increment the position counter
            count += 1
        
        # Check if current is None (position is out of range)
        if not current:
            # Print error message indicating invalid position
            print("Position out of range")
            # Exit the function
            return
        
        # Set new_node's next to point to the node that comes after current (preserves list)
        new_node.next = current.next
        # Insert the new node by making current point to it
        current.next = new_node
    
    # Method to remove the first node that contains the specified data
    def remove_node(self, data):
        """Remove the first node with the specified data"""
        # Check if the list is empty
        if not self.head:
            # Exit immediately if list is empty
            return
        
        # Check if the head node contains the data to be removed
        if self.head.data == data:
            # Move head to the next node (effectively removing the old head)
            self.head = self.head.next
            # Exit the function
            return
        
        # Start from the head node for traversal
        current = self.head
        # Traverse the list to find the node containing the data
        while current.next:
            # Check if the next node contains the data we're looking for
            if current.next.data == data:
                # Remove the next node by skipping over it (bypass to the node after it)
                current.next = current.next.next
                # Exit the function
                return
            # Move to the next node to continue searching
            current = current.next
    
    # Method to search for a node containing specific data in the linked list
    def search(self, data):
        """Search for a node with the specified data and return its index"""
        # Start from the head node
        current = self.head
        # Initialize index counter to track position of current node
        index = 0
        # Traverse the entire list
        while current:
            # Check if current node's data matches the search data
            if current.data == data:
                # Return the index (position) if data is found
                return index
            # Move to the next node to continue searching
            current = current.next
            # Increment index for each node we move past
            index += 1
        # Return -1 if data is not found after traversing entire list
        return -1
    
    # Method to display/print all elements in the linked list
    def display(self):
        """Print all elements in the linked list"""
        # Create an empty list to store string representations of data
        elements = []
        # Start from the head node
        current = self.head
        # Traverse all nodes in the linked list
        while current:
            # Convert current node's data to string and add to elements list
            elements.append(str(current.data))
            # Move to the next node
            current = current.next
        # Print elements joined by " -> " arrow, or print "Empty list" if no elements
        print(" -> ".join(elements) if elements else "Empty list")
    
    # Method to get the total number of nodes in the linked list
    def get_length(self):
        """Return the length of the linked list"""
        # Initialize counter to keep track of number of nodes
        count = 0
        # Start from the head node
        current = self.head
        # Traverse through all nodes
        while current:
            # Increment counter for each node encountered
            count += 1
            # Move to the next node
            current = current.next
        # Return the total count of nodes
        return count
    
    # Method to reverse the entire linked list (reverse direction of all node pointers)
    def reverse(self):
        """Reverse the linked list"""
        # Initialize prev to None (there's no node before the current head)
        prev = None
        # Start from the head node
        current = self.head
        
        # Traverse through all nodes in the list
        while current:
            # Store reference to next node before changing current.next
            next_node = current.next
            # Reverse the pointer: make current node point to previous node instead of next
            current.next = prev
            # Move prev to current node for the next iteration
            prev = current
            # Move current to the next node
            current = next_node
        
        # Update head to point to the last node (which is now the first after reversal)
        self.head = prev


# Check if this script is being run directly (not imported as a module)
if __name__ == "__main__":
    # Create a new empty LinkedList instance
    ll = LinkedList()
    
    # Add elements to the end of the list one by one
    ll.add_at_end(10)
    ll.add_at_end(20)
    ll.add_at_end(30)
    # Add an element at the beginning of the list
    ll.add_at_beginning(5)
    # Add an element at a specific position (position 2)
    ll.add_at_position(15, 2)
    
    # Print a header message
    print("Linked List:")
    # Display the entire linked list
    ll.display()
    
    # Print the length of the linked list
    print(f"Length: {ll.get_length()}")
    # Search for value 20 in the list and print its index (returns -1 if not found)
    print(f"Search 20: {ll.search(20)}")
    # Search for value 100 in the list and print its index (returns -1 if not found)
    print(f"Search 100: {ll.search(100)}")
    
    # Remove the node containing value 20
    ll.remove_node(20)
    # Print a message indicating removal operation
    print("\nAfter removing 20:")
    # Display the linked list after removal
    ll.display()
    
    # Reverse the entire linked list
    ll.reverse()
    # Print a message indicating reversal operation
    print("\nReversed:")
    # Display the reversed linked list
    ll.display()    