from jovian.pythondsa import evaluate_test_cases,evaluate_test_case


def test_location(cards,query,mid):
    mid_number=cards[mid]
    if mid_number == query:
        if mid-1>=0 and cards[mid-1] == query:
            return 'left'
        else:
            return 'found'
        
    elif mid_number<query:
        return 'left'
    else:
        return 'right'










cards=[10,9,8,7,6,5,4,3,2,1]
def locate_card(cards, query):
    beg = 0
    end = len(cards) - 1
    
    while beg <= end:
        mid=(beg+end)//2
        result = test_location(cards,query,mid)
        
        if result == 'found':
            return mid
        elif result == 'left':
            end=mid-1
        elif result == 'right':
            beg=mid+1
    return -1




test={
    'input': {
        'cards':[13,11,10,7,4,3,1,0],
        'query':7
        },
    'output':3
    }

tests=[]
tests.append(test)
# Card is nearer to the end.
tests.append({
    'input': {
        'cards':[13,11,10,7,4,3,1,0],
        'query':1
        },
    'output':6
    })

# Card is the last item in the list.
tests.append({
    'input':{
        'cards':[-3,-1,-9,-127],
        'query': -127
    },
    'output': 3
    }
)

# There is only one card in the list.
tests.append({
    'input':{
        'cards':[6],
        'query': 6
    },
    'output': 0
})

# There is no query present in the cards.

tests.append({
    'input':{
        'cards':[9,7,5,2,-9],
        'query':4
    },
    'output':-1
})

#Cards is empty.

tests.append({
    'input':{
        'cards':[],
        'query':7
    },
    'output':-1
})

# Numbers can repeat in cards.

tests.append({
    'input':{
        'cards':[8,8,6,6,6,6,6,3,2,2,2,0,0,0],
        'query': 3   
    },
    'output': 7
})

#query occurs many times.
tests.append({
    'input':{
        'cards':[8,8,6,6,6,6,6,6,3,2,2,2,0,0,0],
        'query':6        
    },
    'output':2
})

#evaluate_test_cases(locate_card,tests)



#Binary vs Linear Search

def locate_card_linear(cards,query):
    position=0
    while position<len(cards):
        if cards[position]==query:
            return position
        position+=1
        
    return -1

large_test={
    'input':{
        'cards':list(range(100000000,0,-1)),
        'query':2
    },
    'output':99999998
}
result,passed,runtime=evaluate_test_case(locate_card_linear,large_test,display=False)
print("This is the testcase for linear search with a large array.")
print(f"Result:{result} \n Passed:{passed} \n Runtime:{runtime}")

result,passed,runtime=evaluate_test_case(locate_card,large_test,display=False)
print("This is the testcase for binary search with a large array.")
print(f"Result:{result} \n Passed:{passed} \n Runtime:{runtime}")