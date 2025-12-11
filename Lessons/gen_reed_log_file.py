def read_log_file(file_path):
    """
    Генератор для чтения больших файлов построчно
    Args: 
        file_path (str): путь к файлу
    Yields:
        tuple: возвращает кортеж (int номер строки, str - oчередная строка файла)
    """
    with open(file_path, 'r') as f:
        for line_num, line in enumerate(f, 1):
            yield line_num, line
    
    
    
#test
for line_num, line in read_log_file("server.log"):
    if "ERROR" in line.upper():             #ERROR - for server, bat vsc log Error.
        print(f'Найдена ошибка в строке:{line_num} {line.strip()}')