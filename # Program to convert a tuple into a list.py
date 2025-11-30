# Program to convert a tuple into a list

# Method 1: Using list() function
def tuple_to_list_method1(input_tuple):
    """Convert tuple to list using list() constructor"""
    return list(input_tuple)

# Method 2: Using list comprehension
def tuple_to_list_method2(input_tuple):
    """Convert tuple to list using list comprehension"""
    return [item for item in input_tuple]

# Method 3: Using unpacking
def tuple_to_list_method3(input_tuple):
    """Convert tuple to list using unpacking"""
    return [*input_tuple]

# Example usage
if __name__ == "__main__":
    # Sample tuple
    my_tuple = (1, 2, 3, 4, 5)
    
    print("Original Tuple:", my_tuple)
    print("Type:", type(my_tuple))
    print()
    
    # Method 1
    list1 = tuple_to_list_method1(my_tuple)
    print("Method 1 - Using list():", list1)
    print("Type:", type(list1))
    print()
    
    # Method 2
    list2 = tuple_to_list_method2(my_tuple)
    print("Method 2 - Using list comprehension:", list2)
    print("Type:", type(list2))
    print()
    
    # Method 3
    list3 = tuple_to_list_method3(my_tuple)
    print("Method 3 - Using unpacking:", list3)
    print("Type:", type(list3))
    print()
    
    # Example with different data types
    mixed_tuple = ("apple", 42, 3.14, True, [1, 2])
    print("Mixed Tuple:", mixed_tuple)
    print("Converted to List:", list(mixed_tuple))
    print()
    
    # User input example
    print("=== Interactive Conversion ===")
    user_input = input("Enter values separated by commas: ")
    user_tuple = tuple(user_input.split(','))
    user_list = list(user_tuple)
    print(f"Tuple: {user_tuple}")
    print(f"List: {user_list}")