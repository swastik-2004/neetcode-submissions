class MyHashSet:

    def __init__(self):
        self.m=[-1]*1009
        

    def add(self, key: int) -> None:
        index=key%1009
        self.m[index]=key

    def remove(self, key: int) -> None:
        index=key%1009
        self.m[index]=-1        

    def contains(self, key: int) -> bool:
        index=key%1009
        if self.m[index]<0:
            return False
        else:
            return True

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)