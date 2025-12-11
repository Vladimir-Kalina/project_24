n = int(input()) #   число попыток решить задачу
result_list = [] #   список с строками (имя: результат)

for i in range(n):
    result_list.append(input())
    
count_correct = 0
set_correct_user_name = set()


for i in result_list:
    check_tupl = i.partition(': ')
    if check_tupl[-1] == 'Correct':
        count_correct += 1
        set_correct_user_name.add(check_tupl[0])
        
      
procent_correct = int((n / count_correct) * 100 + 0,5)
      
    
if set_correct_user_name:
    print(f'Верно решили {len(set_correct_user_name)} учащихся/nИз всех попыток {procent_correct}% верных')
else:
    print('Вы можете стать первым, кто решит эту задачу')