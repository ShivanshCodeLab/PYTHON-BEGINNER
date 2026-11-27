# Question: Implement recursive binary search on a sorted list.
def bsearch(arr, l, r, key):
    if l > r:
        return -1
    mid = (l + r) // 2
    if arr[mid] == key:
        return mid
    if arr[mid] > key:
        return bsearch(arr, l, mid - 1, key)
    return bsearch(arr, mid + 1, r, key)

arr = [2, 6, 12, 18, 25, 33]
print("Index of 18:", bsearch(arr, 0, len(arr) - 1, 18))
