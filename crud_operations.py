#!/usr/bin/env python3
"""
CRUD Operations for Lists and Dictionaries
This script demonstrates Create, Read, Update, Delete operations for both lists and dictionaries.
"""

class ListCRUD:
    """Class to handle CRUD operations on lists"""
    
    def __init__(self):
        self.data = []
    
    def create(self, item):
        """Create: Add an item to the list"""
        self.data.append(item)
        print(f"Added '{item}' to the list")
        return True
    
    def read(self, index=None):
        """Read: Display all items or a specific item by index"""
        if not self.data:
            print("List is empty")
            return None
        
        if index is None:
            print("Current list:", self.data)
            return self.data
        else:
            try:
                item = self.data[index]
                print(f"Item at index {index}: {item}")
                return item
            except IndexError:
                print(f"Index {index} is out of range")
                return None
    
    def update(self, index, new_item):
        """Update: Modify an item at a specific index"""
        try:
            old_item = self.data[index]
            self.data[index] = new_item
            print(f"Updated item at index {index}: '{old_item}' -> '{new_item}'")
            return True
        except IndexError:
            print(f"Index {index} is out of range")
            return False
    
    def delete(self, index=None, item=None):
        """Delete: Remove an item by index or by value"""
        if not self.data:
            print("List is empty")
            return False
        
        if index is not None:
            try:
                removed_item = self.data.pop(index)
                print(f"Deleted item at index {index}: '{removed_item}'")
                return True
            except IndexError:
                print(f"Index {index} is out of range")
                return False
        
        elif item is not None:
            try:
                self.data.remove(item)
                print(f"Deleted item: '{item}'")
                return True
            except ValueError:
                print(f"Item '{item}' not found in list")
                return False
        
        else:
            print("Please specify either index or item to delete")
            return False


class DictCRUD:
    """Class to handle CRUD operations on dictionaries"""
    
    def __init__(self):
        self.data = {}
    
    def create(self, key, value):
        """Create: Add a key-value pair to the dictionary"""
        if key in self.data:
            print(f"Key '{key}' already exists. Use update() to modify it.")
            return False
        
        self.data[key] = value
        print(f"Added: {key} = {value}")
        return True
    
    def read(self, key=None):
        """Read: Display all items or a specific item by key"""
        if not self.data:
            print("Dictionary is empty")
            return None
        
        if key is None:
            print("Current dictionary:", self.data)
            return self.data
        else:
            if key in self.data:
                value = self.data[key]
                print(f"{key} = {value}")
                return value
            else:
                print(f"Key '{key}' not found")
                return None
    
    def update(self, key, new_value):
        """Update: Modify the value for a specific key"""
        if key in self.data:
            old_value = self.data[key]
            self.data[key] = new_value
            print(f"Updated: {key} = {old_value} -> {new_value}")
            return True
        else:
            print(f"Key '{key}' not found. Use create() to add new items.")
            return False
    
    def delete(self, key):
        """Delete: Remove a key-value pair by key"""
        if key in self.data:
            value = self.data.pop(key)
            print(f"Deleted: {key} = {value}")
            return True
        else:
            print(f"Key '{key}' not found")
            return False


def demonstrate_list_crud():
    """Demonstrate CRUD operations on a list"""
    print("\n" + "="*50)
    print("LIST CRUD OPERATIONS DEMO")
    print("="*50)
    
    list_crud = ListCRUD()
    
    # Create operations
    print("\n--- CREATE Operations ---")
    list_crud.create("Apple")
    list_crud.create("Banana")
    list_crud.create("Cherry")
    list_crud.create("Date")
    
    # Read operations
    print("\n--- READ Operations ---")
    list_crud.read()  # Read all
    list_crud.read(1)  # Read specific index
    list_crud.read(10)  # Try invalid index
    
    # Update operations
    print("\n--- UPDATE Operations ---")
    list_crud.update(1, "Blueberry")
    list_crud.update(10, "Invalid")  # Try invalid index
    list_crud.read()  # Show updated list
    
    # Delete operations
    print("\n--- DELETE Operations ---")
    list_crud.delete(index=0)  # Delete by index
    list_crud.delete(item="Cherry")  # Delete by value
    list_crud.delete(item="Nonexistent")  # Try to delete non-existent item
    list_crud.read()  # Show final list


def demonstrate_dict_crud():
    """Demonstrate CRUD operations on a dictionary"""
    print("\n" + "="*50)
    print("DICTIONARY CRUD OPERATIONS DEMO")
    print("="*50)
    
    dict_crud = DictCRUD()
    
    # Create operations
    print("\n--- CREATE Operations ---")
    dict_crud.create("name", "John Doe")
    dict_crud.create("age", 30)
    dict_crud.create("city", "New York")
    dict_crud.create("occupation", "Engineer")
    dict_crud.create("name", "Jane Doe")  # Try to create duplicate key
    
    # Read operations
    print("\n--- READ Operations ---")
    dict_crud.read()  # Read all
    dict_crud.read("name")  # Read specific key
    dict_crud.read("email")  # Try non-existent key
    
    # Update operations
    print("\n--- UPDATE Operations ---")
    dict_crud.update("age", 31)
    dict_crud.update("email", "john@example.com")  # Try to update non-existent key
    dict_crud.read()  # Show updated dictionary
    
    # Delete operations
    print("\n--- DELETE Operations ---")
    dict_crud.delete("city")
    dict_crud.delete("email")  # Try to delete non-existent key
    dict_crud.read()  # Show final dictionary


def interactive_menu():
    """Interactive menu for testing CRUD operations"""
    list_crud = ListCRUD()
    dict_crud = DictCRUD()
    
    while True:
        print("\n" + "="*50)
        print("INTERACTIVE CRUD OPERATIONS MENU")
        print("="*50)
        print("1. List Operations")
        print("2. Dictionary Operations")
        print("3. Run Demonstrations")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            list_menu(list_crud)
        elif choice == "2":
            dict_menu(dict_crud)
        elif choice == "3":
            demonstrate_list_crud()
            demonstrate_dict_crud()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


def list_menu(list_crud):
    """Interactive menu for list operations"""
    while True:
        print("\n--- LIST OPERATIONS ---")
        print("1. Create (Add item)")
        print("2. Read (View items)")
        print("3. Update (Modify item)")
        print("4. Delete (Remove item)")
        print("5. Back to main menu")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            item = input("Enter item to add: ")
            list_crud.create(item)
        elif choice == "2":
            print("1. View all items")
            print("2. View specific item by index")
            read_choice = input("Enter choice (1-2): ").strip()
            if read_choice == "1":
                list_crud.read()
            elif read_choice == "2":
                try:
                    index = int(input("Enter index: "))
                    list_crud.read(index)
                except ValueError:
                    print("Invalid index. Please enter a number.")
        elif choice == "3":
            try:
                index = int(input("Enter index to update: "))
                new_item = input("Enter new value: ")
                list_crud.update(index, new_item)
            except ValueError:
                print("Invalid index. Please enter a number.")
        elif choice == "4":
            print("1. Delete by index")
            print("2. Delete by value")
            delete_choice = input("Enter choice (1-2): ").strip()
            if delete_choice == "1":
                try:
                    index = int(input("Enter index to delete: "))
                    list_crud.delete(index=index)
                except ValueError:
                    print("Invalid index. Please enter a number.")
            elif delete_choice == "2":
                item = input("Enter item to delete: ")
                list_crud.delete(item=item)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")


def dict_menu(dict_crud):
    """Interactive menu for dictionary operations"""
    while True:
        print("\n--- DICTIONARY OPERATIONS ---")
        print("1. Create (Add key-value pair)")
        print("2. Read (View data)")
        print("3. Update (Modify value)")
        print("4. Delete (Remove key-value pair)")
        print("5. Back to main menu")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            key = input("Enter key: ")
            value = input("Enter value: ")
            dict_crud.create(key, value)
        elif choice == "2":
            print("1. View all data")
            print("2. View specific value by key")
            read_choice = input("Enter choice (1-2): ").strip()
            if read_choice == "1":
                dict_crud.read()
            elif read_choice == "2":
                key = input("Enter key: ")
                dict_crud.read(key)
        elif choice == "3":
            key = input("Enter key to update: ")
            new_value = input("Enter new value: ")
            dict_crud.update(key, new_value)
        elif choice == "4":
            key = input("Enter key to delete: ")
            dict_crud.delete(key)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    print("Python CRUD Operations for Lists and Dictionaries")
    print("This script demonstrates Create, Read, Update, Delete operations")
    
    # You can uncomment any of these to run different modes:
    
    # Run demonstrations automatically
    demonstrate_list_crud()
    demonstrate_dict_crud()
    
    # Or run interactive menu (comment out the demonstrations above)
    # interactive_menu()