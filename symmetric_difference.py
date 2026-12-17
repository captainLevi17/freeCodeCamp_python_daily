'''
Symmetric Difference
Given two arrays, return a new array containing the symmetric difference of them.

The symmetric difference between two sets is the set of values that appear in either set, but not both.
Return the values in the order they first appear in the input arrays.
'''

def difference(arr1, arr2):
    print("arr1:", arr1)
    result = []
    for item in arr1:
        if item not in arr2:
            result.append(item)
    for item in arr2:
        if item not in arr1 and item not in result:
            result.append(item)
    return result
