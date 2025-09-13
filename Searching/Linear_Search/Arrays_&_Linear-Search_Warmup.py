#All the input test cases are here.
# Q1 and Q2 test case.
test_cases = [
    # Increasing order
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],

    # Decreasing order
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],

    # Mixed order with duplicates
    [8, 8, 6, 6, 6, 6, 6, 3, 2, 2, 2, 0, 0, 0],

    # Random values (positive + negative)
    [9, -7, 5, 2, -9, 12, -1],

    # All negative numbers
    [-3, -1, -9, -127, -5, -10],

    # Single element (positive)
    [6],

    # Single element (negative)
    [-42],

    # All elements same
    [7, 7, 7, 7, 7],

    # Empty array
    [],

    # Large values
    [10**6, 10**9, 10**8, 10**7],

    # Mixed small & large
    [0, -999999, 1000000, 12345, -1],
]

# Q3 test case.
tests1 = [
    # increasing array - target present
    {'arr': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'target': 7},

    # decreasing array - target absent
    {'arr': [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 'target': 11},

    # duplicates present
    {'arr': [8, 8, 6, 6, 6, 6, 6, 3, 2, 2, 2, 0, 0, 0], 'target': 6},

    # mixed positive + negative
    {'arr': [9, -7, 5, 2, -9, 12, -1], 'target': -9},

    # all negative numbers
    {'arr': [-3, -1, -9, -127, -5, -10], 'target': -127},

    # single element (positive, matches)
    {'arr': [6], 'target': 6},

    # single element (negative, no match)
    {'arr': [-42], 'target': 0},

    # all same elements
    {'arr': [7, 7, 7, 7, 7], 'target': 7},

    # empty array
    {'arr': [], 'target': 5},

    # very large numbers
    {'arr': [10**6, 10**9, 10**8, 10**7], 'target': 10**9},

    # mixed small + large
    {'arr': [0, -999999, 1000000, 12345, -1], 'target': 12345},
]

# Q4 test case.
tests2 = [
    {'arr': [1, 2, 3, 4, 5], 'expected': True},   # perfectly sorted
    {'arr': [5, 4, 3, 2, 1], 'expected': False},  # strictly decreasing

    {'arr': [], 'expected': True},                # empty array (considered sorted)
    {'arr': [10], 'expected': True},              # single element (sorted by default)
    {'arr': [7, 7, 7], 'expected': False},        # all equal (not strictly increasing)

    {'arr': [1, 2, 2, 3], 'expected': False},     # duplicate elements break "strict" condition
    {'arr': [1, 3, 2, 4, 5], 'expected': False},  # out of order in the middle
    {'arr': [-5, -3, -1, 0, 2], 'expected': True},# works with negatives
    {'arr': [-5, -5, -1, 0, 2], 'expected': False},# duplicate negatives fail
    {'arr': [1000000, 2000000, 3000000], 'expected': True}, # very large numbers

    {'arr': [1, 2, 3, 2, 5], 'expected': False},  # decreasing in middle
    {'arr': [1, 2, 3, 4, 3], 'expected': False},  # decreasing at the end
    {'arr': [2, 3, 4, 5, 6], 'expected': True},   # increasing sequence again
]

# Q5 test case.
tests3 = [
    {'arr': [1, 2, 3, 4, 5], 'target': 3, 'expected': 2},   # middle element
    {'arr': [1, 2, 3, 4, 5], 'target': 1, 'expected': 0},   # first element
    {'arr': [1, 2, 3, 4, 5], 'target': 5, 'expected': 4},   # last element
    {'arr': [1, 2, 3, 4, 5], 'target': 6, 'expected': -1},  # not present
    {'arr': [], 'target': 1, 'expected': -1},               # empty array
    {'arr': [7], 'target': 7, 'expected': 0},               # single element, found
    {'arr': [7], 'target': 5, 'expected': -1},              # single element, not found
    {'arr': [2, 2, 2, 2], 'target': 2, 'expected': 0},      # all same elements, target present
    {'arr': [2, 2, 2, 2], 'target': 3, 'expected': -1},     # all same elements, target absent
    {'arr': [-3, -2, -1, 0, 1], 'target': -2, 'expected': 1}, # negative number present
    {'arr': [-3, -2, -1, 0, 1], 'target': 0, 'expected': 3},  # zero present
    {'arr': [10, 20, 30, 20, 10], 'target': 20, 'expected': 3}, # multiple occurrences → first index
]




# Q1 Find maximum element in an array.
'''
def maximum_in_array(arr):
    if not arr:
        return None
    max_val=arr[0]
    for maximum in arr:
        if maximum>max_val:
            max_val=maximum
        
    return max_val

test=[[10,9,8,7,6,5,4,3,2,1],[13,11,10,7,4,3,1,0],[-3,-1,-9,-127],[6],[9,7,5,2,-9],[],[8,8,6,6,6,6,6,3,2,2,2,0,0,0],]


for i in range(len(test)):
    print(maximum_in_array(test[i]))
''' 

'''
# Q2 Find minimum element in an array.
def minimum_in_array(arr):
    if not arr:
        return None
    min_val=arr[0]
    for minimum in arr:
         if min_val>minimum:
            min_val=minimum
    return min_val

for i in range(len(test_cases)):
    print(minimum_in_array(test_cases[i]))

'''


'''
# Q3 Count occurences of an element.
def count_occurences(arr,target):
    count=0
    if not arr:
        return 0
    for element in arr:
        if element == target:
            count+=1
    return count

for i in range(len(tests1)):
    print(count_occurences(tests1[i]['arr'],tests1[i]['target']))

'''

'''
# Q4 Check if the array is sorted (strictly increasing).

def is_array_sorted(arr) -> bool:
    """Checks if the array is sorted in increasing order or not."""
    if not arr:
        return True
    if len(arr)==1:
        return True
    for values in range(1,len(arr)):
        if arr[values]<arr[values-1]:
            return False
        elif arr[values] == arr[values-1]:
            return False
        
    return True

for i in range(len(tests2)):
    print(is_array_sorted(tests2[i]['arr']))
    
'''

# Q5 Find the index of the last occurrence of a given element in an array.

def find_last_occurrence(arr,target):
    if not arr:
        return -1
    index=-1
    for i in range(len(arr)):
        if arr[i]==target:
            index=i
    return index
    
            
for i in range(len(tests3)):
    print(find_last_occurrence(tests3[i]['arr'],tests3[i]['target']))
    