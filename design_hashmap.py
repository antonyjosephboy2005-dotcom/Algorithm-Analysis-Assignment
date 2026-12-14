class MyHashMap:

    def __init__(self):
        self.size = 1009
        self.buckets: list[list[list[int]]] = [[] for _ in range(self.size)]

    def _hash(self, key: int) -> int:
        return key % self.size

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key: int) -> int:
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self.buckets[self._hash(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return
myHashMap = MyHashMap()

myHashMap.put(1, 100)
myHashMap.put(2, 200)

print(myHashMap.get(1))
print(myHashMap.get(2))

myHashMap.remove(1)

print(myHashMap.get(1))
