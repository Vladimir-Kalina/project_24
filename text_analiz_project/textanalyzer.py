# TextAnalizer (основной касс)
#     __init__(self, filename)
#     _check_file_loaded() обработка ошибок анализа файла
#     __enter__() выбор опций
#     word_count()
#     word_frequency()
#     find_patterns() поиск паттернов
#     save_report()

import re
from collections import Counter
import os

class TextAnalizer:
    def __init__(self, filename):
        self.filename = filename
        self.content = None
        
            
    def handle_errors(func):
        def wrapper(self, *args, **kwargs):
            try:
                return func(self, *args, **kwargs)
            except (FileNotFoundError, PermissionError) as e:
                print(f'Ошибка доступа: {e}')
            except (ValueError) as e:
                print(f"Ошибка данных: {e}")
            except KeyboardInterrupt:
                print('Программа прервана прользователем\n      До новых встреч.')
            except Exception as e:
                print(f"Непредвиденная ошибка: {e}")
        return wrapper    
               
               
               
    @handle_errors
    def load_content(self):
        if self.content is None:
            with open(self.filename, 'r', encoding='utf-8') as f:
                self.content = f.read()
        return self.content
                
        
         
    @handle_errors
    def __enter__(self):
            self.load_content()   # ← загружаем контент!
            print('Выбери режим:\nСчетик слов - 1\nЧастота слов - 2\nПоиск паттерна - 3\nвыход - 4')
            
            while True:
                check = input('Мой выбор: ').strip()
                
                if check == '1':
                    #вызываем метод
                    self.word_count()
                
                elif check == '2':
                    
                    self.word_frequency()
                
                elif check == '3':
                    print('Введите искомое значение: ')
                    self.find_patterns()
                
                elif check == '4':
                    break
                
                
                else:
                    print('Неверный ввод, попробуй еще раз')
            
    @handle_errors        
    def word_count(self):
        word_count = 0
        numbers_count = 0
        uniq_word_set = set()
        
        for line in self.content.splitlines():
                    
            split_line = re.findall(r'\b[а-яА-ЯёЁa-zA-Z]+\b', line.lower())  #строку в список
            word_count += len(split_line)   #считаем количество словбез цифр 
            numbers_count += len(re.findall(r"\d+", line))                    
            uniq_word_set.update(set(split_line))  #для подсчета количества уникальных слов(без счета количества повторений)
            
            print(f'Количество слов в тексте {self.filename}: {word_count}\nКоличество цифр: {numbers_count}\nКоличество уникальных слов: {len(uniq_word_set)}')
        return f'\n\nКоличество слов:            {word_count}\n    Количество цифр:            {numbers_count}\n    Количество уникальных слов: {len(uniq_word_set)}'
    
    
    
    @handle_errors
    def word_frequency(self, top_n=10):
            word_counter = Counter()   
            for line in self.content.splitlines():
                words = re.findall(r'\b[а-яА-ЯёЁa-zA-Z]+\b', line.lower())
                word_counter.update(words)
                    
            print('Топ 10 частотных слов:')
            for word, count in word_counter.most_common(top_n):
                print(f'{word} : {count}')  
                                 
            return f'\n\nТоп 10 частотных слов:\n{word_counter.most_common(top_n)}'
        
        
    @handle_errors        
    def find_patterns(self):
        
            
            #реализую через алгоритм бойера-мура
            pattern = input()
            bad_char = {}
            positions = {}
            result_patern = ''
            with open(self.filename, 'r', encoding='utf-8') as text:
                
                if not pattern or not text:
                    result_patern = 'Нет совпадений'
                
                for i in range(len(pattern)):
                    bad_char[pattern[i]] = i
                
                
                line_numb = 0
                for line in text:
                    
                    s = 0   #сдвиг
                    while s <= len(line) - len(pattern):
                        j = len(pattern) - 1 
                        
                        while j >= 0 and pattern[j] == line[s+j]:
                            j -= 1
                        
                        if j < 0:
                            positions[line_numb] = s # сохраняем номер строки и позицию в строке
                            s += 1   #сдвигаем на 1 для поиска следующего
                        
                        else:
                            bad_char_pos = bad_char.get(line[s + j], -1)
                            s += max(1, j - bad_char_pos)
                            
                    line_numb += 1
            
            len_pos = len(positions)
            result_patern = (f'Всего совпадений: {len_pos}\n')
            co = 1
            for kes, value in positions.items():
                result_patern += (f'{co})  Строка: {kes} индекс: {value}\n')
                co+=1
            print(result_patern)
            return result_patern
        
        
        
    def save_report(self, wr_filename=None):
            if wr_filename is None:
                wr_filename = input(f"Куда сохранить отчет?\nВведите путь:  ")
            try:
                with open(wr_filename, 'w', encoding='utf-8') as f:
                    print("Начинаю запись: ...")
                    f.write(f"Отчет анализа файла:\n{self.filename}")
                    f.write(self.word_count())
                    f.write(self.word_frequency())
                    pattern = input('Добавить отчет о поиске паттерна?  N(нет) / Y(да):  ')
                    while True:
                        if pattern == 'Y':
                            f.write(self.find_patterns())
                            print('Отчет сохранен.')
                            break
                        elif pattern == "N":
                            print('Отчет сохранен.')
                            break
                        else:
                            print(f"не верная команда.\nДобавить отчет о поиске паттерна?  N(нет) / Y(да):  ")
            except PermissionError:
                print("❌ Нет прав для записи")
            except OSError as e:
                print(f"❌ Ошибка файловой системы: {e}")
        
        
        
        


def main():
    try:
        while True:  
            print("Главное меню:")  
            print('Анализировать файл - 1\nВыход - 2')
            
            choice = input('Мой выбор:  ').strip()    
            if choice == '1':  
                file_path = input("Укажите путь к файлу:  ").strip()      
                main_objekt = TextAnalizer(file_path)
                
                if not os.path.isfile(file_path):
                    raise ValueError("Файл не существует или это не файл")
                # Проверка размера
                if os.path.getsize(file_path) == 0:
                    raise ValueError("Файл пустой")
                
                main_objekt.__enter__()
                
            elif choice == '2':
                    print('До новых встреч, космический путник!')
                    break
    except Exception as e:
        print(f"Ошибка: {e}")
    except KeyboardInterrupt:
        print('Программа прервана прользователем\n      До новых встреч.')
    except (PermissionError) as e:
            print(f'Ошибка доступа: {e}')
    except (FileNotFoundError) as e:
            print(f'файл не найден, ошибка: {e}')       
            
            
if __name__ == "__main__":
    main ()    
    
    
    
    
# тест работы
# text_file = text_analiz_project\\test_100_words.txt 
# text_file1000 = text_analiz_project\test_1000_word.txt
# '
