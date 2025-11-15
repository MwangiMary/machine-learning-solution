# Task 1: AI-Powered Code Completion Demonstration
# Use GitHub Copilot to generate the function body by typing the signature and docstring.

def sort_list_of_dicts(data_list, sort_key, reverse=False):
    """
    Sorts a list of dictionaries by a specified key.

    Args:
        data_list (list): The list of dictionaries to be sorted.
        sort_key (str): The dictionary key to sort by.
        reverse (bool, optional): Sort in descending order if True. Defaults to False.

    Returns:
        list: The sorted list of dictionaries.
    """
    # Expected AI-Suggested (Pythonic/Efficient) Implementation:
    return sorted(data_list, key=lambda x: x[sort_key], reverse=reverse)

# --- Demonstration ---
data_to_sort = [
    {'name': 'Charlie', 'score': 78},
    {'name': 'Alice', 'score': 85},
    {'name': 'Bob', 'score': 92}
]

# Example: Sort by score in descending order
sorted_data = sort_list_of_dicts(data_to_sort, 'score', reverse=True)
print("Original Data:", data_to_sort)
print("Sorted Data (by score, descending):", sorted_data)