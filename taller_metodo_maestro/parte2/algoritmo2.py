def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1

if __name__ == '__main__':
    lista = [11, 12, 22, 25, 34, 64, 90]
    target = 25
    
    indice = binary_search(lista, target)
    print(f"Lista: {lista}")
    print(f"Buscando: {target}")
    
    if indice != -1:
        print(f"Elemento encontrado en la posición: {indice}")
    else:
        print("Elemento no encontrado")

"""
T(n) = T(n/2) + O(1)
a = 1
b = 2
log_2(1) = 0
complejidad T(n) = O(log n)"""



