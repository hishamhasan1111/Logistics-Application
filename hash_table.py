class HashTable:
    def __init__(self, size=40):

        # making each bucket a list
        self.table = [[] for _ in range(size)]

    def insert(self, key, item):   #inserting a key-value pair
        #computing index using hashing function
        index = hash(key) % len(self.table)
        bucket = self.table[index]
        #checking if key already exists, then we update the value
        for pair in bucket:
            if pair[0] == key:
                pair[1] = item
                return
        bucket.append([key, item]) #if key is not found then we add a new pair

    def search(self, key): #searching for a package using its key
        index = hash(key) % len(self.table)
        bucket = self.table[index]
        for pair in bucket:
            if pair[0] == key:
               return pair[1]

        return None