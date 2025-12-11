cripto = input()
cripto_dict = {}
decr = {}
result = ''
for i in cripto:
    if i not in cripto_dict:
        cripto_dict[i] = 1
    else:
        cripto_dict[i] += 1
       
for _ in range(int(input())):
    x = input()
    decr[int(x[-1])] = x[0]

for i in cripto:
    result += decr[cripto_dict[i]]
    
print(result)