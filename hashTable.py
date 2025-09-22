# create a chaining list
hash_table = [[] for _ in range(10)]

# get an index for the given value 
def hash_function(value):
    hash_val = 0
    for char in value:
        hash_val = (hash_val * 31 + ord(char)) % len(hash_table)
    return hash_val

# add a key and value as pair and by index into the list
def add(key,value):
    index = hash_function(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            pair[1] = value
            return
    hash_table[index].append([key,value])


# return True or False if the key is found
def contains(key):
    index = hash_function(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            return True
    return False

    

# remove a pair by index
def remove(key):
    if contains(key):
        index = hash_function(key)
        for pair in hash_table[index]:
            if pair[0] == key:
                hash_table[index].remove(pair)
                return True
    return False

# display the hash table 
def display():
    for i, bucket in enumerate(hash_table):
        print(f"{i}: {bucket}")
    
# get the length of the hash table
def size():
    return sum(len(bucket) for bucket in hash_table)

# clear all lists 
def clear():
    for i in range(len(hash_table)):
        hash_table[i] = []

def get(key):
    index = hash_function(key)
    for pair in hash_table[index]:
        if pair[0] == key:
            return pair[1]
    return None
    


    



add('pete',10)
add('henry',20)
add('richard',30)
add("james",40)
add('sayid',50)
add('younes',60)
add('noura',70)
add('khadija',90)

print("\nGet Value")
for key in ['pete','henry','richard','james','sayid','younes','noura','khadija']:
    print(get(key))

print("\nRemove key")
for key in ['pete','henry','richard','james','sayid','younes','noura','khadija']:
    remove(key)

display()