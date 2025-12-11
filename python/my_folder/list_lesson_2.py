inp_string = input().split()

tupl_list = [[inp_string[0]]]
i = 0
check = 0
for char in inp_string:
    if i+1 < len(inp_string) and char == inp_string[i+1]:
        tupl_list[check].append(inp_string[i+1])
        i += 1
        
    elif i+1 < len(inp_string) and char != inp_string[i+1]:
        tupl_list.append(list(inp_string[i+1]))
        i += 1
        check +=1
  
            
print(tupl_list)    