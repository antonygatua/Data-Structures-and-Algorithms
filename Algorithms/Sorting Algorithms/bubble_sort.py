"""
Bubble Sort Algorithm
It sorts a list of numbers in ascending/descending order using pairwise comparisons and swaps.
It’s simple but slow for large datasets mainly used for learning purposes, not production.
"""

def bubble_sort_asc(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1): # Reduce comparisons each pass 
            if arr[j] > arr[j+1]: # Swap if out of order
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

def bubble_sort_desc(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1): # Reduce comparisons each pass 
            if arr[j] < arr[j+1]: # Swap if out of order
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

if __name__ == "__main__":
    numbers = [65, 34, 25, 12, 22, 11, 22, 90]
    
    sorted_numbers_asc = bubble_sort_asc(numbers)
    print("Sorted Array Ascending: ", sorted_numbers_asc)

    sorted_numbers_desc = bubble_sort_desc(numbers)
    print("Sorted Array Descending: ", sorted_numbers_desc)