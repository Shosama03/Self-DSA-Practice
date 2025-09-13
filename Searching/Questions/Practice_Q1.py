'''
You are given list of numbers, obtained by rotating a sorted list an unknown number of times.
Write a function to determine the minimum number of times the original sorted list was rotated to obtain the given list.
Your function should have the worst-case complexity of O(log N), where N is the length of the list.
You can assume that all the numbers in the list are unique.

Example: The list [5, 6, 9, 0, 2, 3, 4] was obtained by rotating the sorted list [0, 2, 3, 4, 5, 6, 9] 3 times.

We define "rotating a list" as removing the last element of the list and adding it before the first element.
E.g. rotating the list [3, 2, 4, 1] produces [1, 3, 2, 4].

"Sorted list" refers to a list where the elements are arranged in the increasing order e.g. [1, 3, 5, 7].
'''

from jovian.pythondsa import evaluate_test_case

    
            
'''        
#First try using Linear Search.    
def count_rotations(nums):
    first=0
    for num in range(1,len(nums)):
        if nums[num]<nums[first]:
            first=num
            
    return first
  
'''         
#Second try using Binary search.
def count_rotations(nums):
    lo,hi=0,len(nums)-1
    if nums[lo]<=nums[hi]:
        return lo
    while lo<hi:
        mid=(lo+hi)//2
        if nums[mid]<=nums[hi]:
            hi=mid
        elif nums[mid]>nums[hi]:
            lo=mid+1
            
    return lo
        

    
    

# Case 1: Single element
test0 = {
    'input': {
        'nums': [7],
    },
    'output': 0
}

# Case 2: Two elements, rotated
test1 = {
    'input': {
        'nums': [2, 1],
    },
    'output': 1
}

# Case 3: Two elements, not rotated
test2 = {
    'input': {
        'nums': [1, 2],
    },
    'output': 0
}

# Case 4: Already sorted (no rotation)
test3 = {
    'input': {
        'nums': [1, 2, 3, 4, 5],
    },
    'output': 0
}

# Case 5: Rotated once
test4 = {
    'input': {
        'nums': [5, 1, 2, 3, 4],
    },
    'output': 1
}

# Case 6: Rotated twice
test5 = {
    'input': {
        'nums': [4, 5, 1, 2, 3],
    },
    'output': 2
}

# Case 7: Rotated at the middle
test6 = {
    'input': {
        'nums': [3, 4, 5, 1, 2],
    },
    'output': 3
}

# Case 8: Rotated just before last element
test7 = {
    'input': {
        'nums': [2, 3, 4, 5, 1],
    },
    'output': 4
}

# Case 9: Large values
test8 = {
    'input': {
        'nums': [1000000007, 2000000000, 5, 10, 99, 1000],
    },
    'output': 2
}

# Case 10: Large sorted array (no rotation)
test9 = {
    'input': {
        'nums': list(range(1, 100001)),
    },
    'output': 0
}

# Case 11: Large array rotated once
test10 = {
    'input': {
        'nums': [100000] + list(range(1, 100000)),
    },
    'output': 1
}

# 🚀 Case 12: Large stress case (rotation in middle)
test11 = {
    'input': {
        'nums': list(range(100000, 200001)) + list(range(1, 100000)),
    },
    'output': 100001
}


tests = [test0, test1, test2, test3, test3, test5, test6, test7,test8,test9,test10,test11]


for i in range(len(tests)):
    evaluate_test_case(count_rotations,tests[i])

