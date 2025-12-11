n = int(input('Количество участников: '))
k = int(input('Шаг выбывания: ')) - 1

n_user_list = [i for i in range(1, n+1)]
winer = None
kill_index = 0
while True:
    kill_index += k
    if len(n_user_list) == 1:
        winer = n_user_list[0]
        print(f'Остаётся {winer}')
        break
    while kill_index > len(n_user_list) - 1:
        kill_index -= len(n_user_list)
    if winer == None:
        dead_count = n_user_list.pop(kill_index)
        print(f'{dead_count} выбывает.')