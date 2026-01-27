from lru_cache import LruCache

lru = LruCache(3)

lru.put(1, 10)
lru.put(2, 20)
lru.put(3, 30)
print(lru.get(3))
lru.put(4, 40)
print(lru.get(1))
