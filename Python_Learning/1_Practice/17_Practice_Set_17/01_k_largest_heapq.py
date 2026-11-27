# Question: Find the K largest elements in a list using heapq.nlargest().
import heapq

nums = [12, 45, 7, 89, 23, 56, 3]
print("Top 3:", heapq.nlargest(3, nums))
