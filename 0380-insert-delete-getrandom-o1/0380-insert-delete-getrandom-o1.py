import random

class RandomizedSet:
    def __init__(self):
        self.nums = []          # Values store karne ke liye
        self.val_to_idx = {}    # {value: index_in_nums}

    def insert(self, val):
        if val in self.val_to_idx:
            return False
        self.val_to_idx[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val):
        if val not in self.val_to_idx:
            return False
        
        # Jis index ko hatana hai, wahan last element daal do
        idx = self.val_to_idx[val]
        last_val = self.nums[-1]
        
        self.nums[idx] = last_val
        self.val_to_idx[last_val] = idx
        
        # Last element aur purana map entry hata do
        self.nums.pop()
        del self.val_to_idx[val]
        return True

    def getRandom(self):
        return random.choice(self.nums)
