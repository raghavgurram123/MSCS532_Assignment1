# insertion_sort.py

def insertion_sort_desc(arr):
    """
    Function to perform insertion sort in decreasing order.
    :param arr: List of integers to be sorted
    :return: Sorted list in decreasing order
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements that are smaller than key to one position ahead
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


if __name__ == "__main__":
    # Example array
    numbers = [12, 4, 56, 17, 8, 99, 23]
    print("Original array:", numbers)
    sorted_numbers = insertion_sort_desc(numbers)
    print("Sorted array (decreasing order):", sorted_numbers)
