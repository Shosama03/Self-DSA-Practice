
from jovian.pythondsa import evaluate_test_case,evaluate_test_cases
#To perform Linear Search on a List
def locate_card(cards,query):
    #Creating a starting position 
    position=0
    
    #Setting up a loop for repition.
    while position<len(cards):
        if cards[position]==query:
            return position
        position+=1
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

for i in range(8):
    result = locate_card(tests[i]['input']['cards'],tests[i]['input']['query'])
    print(result)



#Using Jovian Libarary 
print("-----------------------Using Jovian Library----------------------------")

evaluate_test_cases(locate_card,tests)