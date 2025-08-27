import math
from node import Node

# Implement HashTable >> Rehashing Type with Quadratic Probing :
class HashTable:
    def __init__(self, size=7, threshold=0.7):
        self.size = size # size of array
        self.threshold = threshold
        self.count = 0 # active slots
        self.table = [None] * self.size

    def hash_function(self, key):
        return hash(key) % self.size

    def load_factor(self):
        return self.count / self.size

    def is_prime(self, x):
        if x < 2:
            return False
        y = int(math.sqrt(x))
        for i in range(2, y+1):
            if x % i == 0:
                return False
        return True

    def find_next_prime(self):
        double_size = 2 * self.size
        while not self.is_prime(double_size):
            double_size += 1
        return double_size

    def rehash(self):
        old_table = self.table
        self.size = self.find_next_prime()
        self.table = [None] * self.size
        self.count = 0
        for node in old_table:
            if node is not None:
                self.insert(node.key, node.value)

    def insert(self, key, value):
        self.count += 1
        if self.load_factor() >= self.threshold:
            self.rehash()
        indx = self.hash_function(key)
        nextStep= indx  #use it when a collision occurs, to find an empty slot 
        # Quadratic Probing
        probe = 0 # عدد الخطوات 
        base = 1 
        while probe < self.size:
            if self.table[nextStep] is None:
                self.table[nextStep] = Node(key, value)
                return
            nextStep = (indx + int(math.pow(base,2)) ) % self.size
            probe += 1
            base+=1

    def delete(self, key):
        indx = self.hash_function(key)
        nextStep= indx 
        probe = 0
        base = 1 
        while probe < self.size:
            node = self.table[nextStep]
            if node and node.key == key:
                self.table[nextStep] = None
                self.count -= 1
                return True
            nextStep = (indx + int(math.pow(base,2)) ) % self.size
            probe += 1
            base+=1
        return False

    def search(self, key):
        indx = self.hash_function(key)
        nextStep= indx 
        probe = 0
        base = 1 
        while probe < self.size:
            node = self.table[nextStep]
            if node and node.key == key:
                return node
            nextStep = (indx + int(math.pow(base,2)) ) % self.size
            probe += 1
            base+=1
        return None
    
    def __str__(self):
        result=""
        for node in self.table:
            result+= f"{node} >>"
        return result