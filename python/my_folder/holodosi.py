n = int(input())
value_holodosi = {i: input() for i in range(1, n+1)}
check_list = []
# anton
for i in range(1, n+1): 
    control_slaice = 0
    
    index_char = value_holodosi[i][control_slaice:].find('a')
    if index_char == -1:
        continue
    control_slaice += index_char if index_char != 0 else 1
    
    index_char = value_holodosi[i][control_slaice:].find('n')
    if index_char == -1:
        continue
    control_slaice += index_char if index_char != 0 else 1
    
    index_char = value_holodosi[i][control_slaice:].find('t')
    if index_char == -1:
        continue
    control_slaice += index_char if index_char != 0 else 1
    
    index_char = value_holodosi[i][control_slaice:].find('o')
    if index_char == -1:
        continue
    control_slaice += index_char if index_char != 0 else 1
    
    index_char = value_holodosi[i][control_slaice:].find('n')
    if index_char == -1:
        continue
    control_slaice += index_char if index_char != 0 else 1
      
    check_list.append(i)
        
if check_list != []:
    print(*check_list)







n = int(input())
holodos = {i: input() for i in range(1, n+1)}
result = []

for i in range(1, n+1):
    text = holodos[i]
    pos = 0
    
    for char in 'anton':
        pos = text.find(char, pos)
        if pos == -1:
            break
        pos += 1
    else:
        result.append(i)

if result:
    print(*result)