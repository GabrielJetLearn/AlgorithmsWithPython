arr = [1, 3, 7, 9, 9, 9, 12, 15]
key = 9
start = 0
end = len(arr) - 1

def binary_search(arr, low, high, key):
    mid = (low + high) // 2
    if low <= high:
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            return binary_search(arr, mid + 1, high, key)
        else:
            return binary_search(arr, low, mid - 1, key)
    else:
        return -1

print(binary_search(arr, start, end, key))
