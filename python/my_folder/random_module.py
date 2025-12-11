import random
count = int(input())
over_peaple = []
del_list = []
for i in range(count):
    x =input()
    over_peaple.append(x)
    del_list.append(x)

res_list =[]


for i in range(count):
    if len(del_list) > 0:
        valu = random.choice(del_list)
        if valu == over_peaple[i]:
            while valu == over_peaple[i]:
                valu = random.choice(del_list)
        res_list.append(f"{over_peaple[i]} - {valu}")
        del_list.remove(valu)
    

print(*res_list, sep="       ")