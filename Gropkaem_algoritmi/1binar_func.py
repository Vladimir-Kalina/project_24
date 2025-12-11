def binar(arr, item):
    low = 0
    higt = len(arr) -1 
    
    while low <= higt:
        mid = (low + higt) // 2
        guess = arr[mid]
        if guess == item:
            return mid
        elif guess > item:
            higt = mid - 1
        else:
            low = mid + 1
            
    return None


arr1 = [i*2 for i in range(1,11)]

print(binar(arr1, item=8))
        