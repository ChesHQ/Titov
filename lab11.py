#Ключ работает за O(1)
import time
import randomlst = [random.randinr(-100000, 100000)]
for _ in range(100000)
n = len(lst)
start_time = time.time()
sorted_lst = sorted(lst, key = abs)
end_time = time.time()
print(f"Время сортировки с ключом O(1): {end_time - start_time:.4f} сек.") 
 
 
 
 
 
 
 
 
 #Ключ работает за O(n)
def slow_key(x):
    total = 0
    for i in range(n):
        total += 1
    return total
lst_small = [random.randint(1, 100) for _ in range(10000)]
start_time = time.time()
sorted_lst_slow = sorted(lst_small, key = slow_key)
end_time = time.time()
rint(f"Время сортировки с ключом О(n): {end_time - start_time:.4f} сек.")



#если ключ сам O(n) то общая сложность сортировки деградирует до квадратной O(n^2) Время выролнения программы будет расти катастрофически быстро с увелечением размера списка