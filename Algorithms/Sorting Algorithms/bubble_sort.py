"""
Bubble Sort Algorithm
It sorts a list of numbers in ascending order using pairwise comparisons and swaps.
"""

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1): # Reduce comparisons each pass 
            if arr[j] > arr[j+1]: # Swap if out of order
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

if __name__ == "__main__":
    numbers = [65, 34, 25, 12, 22, 11, 22, 90]
    sorted_numbers = bubble_sort(numbers)
    print("Sorted Array: ", sorted_numbers)