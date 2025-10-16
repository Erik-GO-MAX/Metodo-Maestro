def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x < pivot]
    right = [x for x in arr[1:] if x >= pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

if __name__ == '__main__':
    lista = [64, 34, 25, 12, 22, 11, 90]
    lista_ordenada = quick_sort(lista)
    print(f"Lista original: {lista}")
    print(f"Lista ordenada: {lista_ordenada}")

"""
T(n) = 2 T(n/2) + O(n)
a = 2
b = 2
log_b(a) = log_2(2) = 1
complejidad T(n) = O(n log n)
"""