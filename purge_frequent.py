'''
Purge Most Frequent
Given an array of values, remove all occurrences of the most frequently occurring element and return the resulting array.

If multiple values are tied for most frequent, remove all of them.
Do not change any of the other elements or their order.
'''

def purge_most_frequent(arr):
    from collections import Counter

    # Count the frequency of each element in the array
    frequency = Counter(arr)
    # Find the maximum frequency
    max_freq = max(frequency.values())
    # Identify all elements that have the maximum frequency
    most_frequent_elements = {key for key, value in frequency.items() if value == max_freq}
    # Create a new array excluding the most frequent elements
    result = [x for x in arr if x not in most_frequent_elements]
    return result
    