#Implementation of Search in Rotated Sorted Array
def search_rotated_array(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        # If left side is sorted
        if arr[low] <= arr[mid]:
            if arr[low] <= target < arr[mid]:
                high = mid - 1
            else:
                low = mid + 1
        # If right side is sorted
        else:
            if arr[mid] < target <= arr[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1
# Example usage
arr = [4,5,6,7,0,1,2]
target = 0
result = search_rotated_array(arr, target)