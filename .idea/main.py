from sorting import bubble_sort, quick_sort
from searching import linear_search, binary_search
from lab3 import isPalindrome
from lab5 import findKthLargest


numbers = [5,2,9,1,7]

print("Bubble Sort:", bubble_sort(numbers.copy()))
print("Quick Sort:", quick_sort(numbers.copy()))

print("Linear Search:", linear_search(numbers, 9))

sorted_nums = sorted(numbers)
print("Binary Search:", binary_search(sorted_nums, 7))

print("Palindrome:", isPalindrome("A man a plan a canal Panama"))

print("Kth Largest:", findKthLargest([3,2,1,5,6,4],2))