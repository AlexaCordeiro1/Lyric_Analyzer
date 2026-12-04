# Bootstrap Project - Hw 06 - Hash 

# Global Variables
DEFAULT_CAPACITY = 8
DEFAULT_ALPHA = 0.5

class HashTable:

    #DJB_Hash
    def djb_hash(self, key):
        h = 5381

        for ch in key:
            h = ((h << 5) + h + ord(ch)) &0xFFFFFFFF
        
        return h    


       #Create Hash Table
    def __init__(self, capacity=0, alpha=0):
        if capacity == 0:
            capacity = DEFAULT_CAPACITY
        
        if alpha == 0:
            alpha = DEFAULT_ALPHA

        self.buckets = [None] * capacity #making a list of empty buckets
        self.alpha = alpha
        self.size = 0
        self.capacity = capacity
        self.probes = 0 

    #Locate a Table -> returns either an index or -1
    def locate(self, key):
        i = self.djb_hash(key) % self.capacity

        for j in range(self.capacity):
            if self.buckets[i] is None:
                return i
            elif self.buckets[i][0] == key:
                return i
            else:
                i = (i+1) % self.capacity
                self.probes += 1

        return -1

    #Table Resize
    def resize(self, capacity):
       old_bucks = self.buckets
       self.buckets = [None] * capacity
       self.capacity = capacity
       self.size = 0

       for i in range(len(old_bucks)):
           if old_bucks[i] is not None:
               j = self.locate(old_bucks[i][0])
               self.size += 1             



    # Insert into table -> resize table if needed, then put key/value at locate(key)
    def insert(self, key, value):
        if (self.size/self.capacity) >= self.alpha:
            self.resize(self.capacity *2)

        i = self.locate(key)

        if i == -1:
            return
        elif self.buckets[i] == None:
            self.buckets[i] = [key, value]
            self.size += 1
        else:
            self.buckets[i][1] = value
            
    #Lookup in the table structure
    def lookup(self, key):
        i = self.locate(key)

        if i == -1 or self.buckets[i] is None:
            return -1
        if self.buckets[i][0] == key:
            return self.buckets[i][1]
        
        return -1
        

    #Resizes the current Table structure with the new capacity
    def resize(self, capacity):
        old_buckets = self.buckets
        old_capacity = self.capacity

        self.buckets = [None] * capacity
        self.capacity = capacity
        self.size = 0

        for i in range(old_capacity):
            if old_buckets[i] is not None:
                j = self.locate(old_buckets[i][0])
                self.buckets[j] = old_buckets[i]
                self.size += 1


    #Increment function for word counting
    def increment(self, key):
        count = self.lookup(key)
        if count == -1:
            count = 0
        self.insert(key, count+1)


    #Check if a song contains a word
    def contains(self, key):
        return self.lookup(key) != -1

    
    #Gets every pair out of the table. This will be useful for finding the top words and sorting.
    def items(self):
        result = []

        for pair in self.buckets:
            if pair is not None:
                result.append((pair[0], pair[1]))
        return result