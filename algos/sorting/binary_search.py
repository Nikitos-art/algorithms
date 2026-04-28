def binary_search(arr, target):
    """
    Perform binary search on a sorted array to find the index of the target element.

    Parameters:
        arr (list): A sorted list of elements.
        target: The element to search for.

    Returns:
        int: The index of the target element in the array, or -1 if the element is not found.
    """
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        print(mid)
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1  # Element not found


# Example usage:
arr = [1, 3, 5, 9, 11, 13]
target = 11
index = binary_search(arr, target)
if index != -1:
    print(f"Element {target} found at index {index}.")
else:
    print(f"Element {target} not found in the array.")
