# Палиндром: Напишите функцию, которая проверяет, является ли строка палиндромом

def palendrom(my_string):
    if my_string == '':
        return True
    if type(my_string) != str:
        return False
    my_string = ''.join(my_string.lower().split())
    return my_string == my_string[::-1]
    
def test_palindrome_function(your_function):
    """Тестирующая функция для вашего палиндрома"""
    
    test_cases = [
        # Палиндромы (ожидается True)
        ("radar", True),
        ("Racecar", True),
        ("а роза упала на лапу Азора", True),
        ("12321", True),
        ("madam", True),
        ("a", True),
        ("wasitacaroracatisaw", True),
        ("топот", True),
        ("a man a plan a canal panama", True),
        ("Mr. Owl ate my metal worm", True),
        
        # Не палиндромы (ожидается False)
        ("hello", False),
        ("racecar!", False),
        ("12345", False),
        ("Python", False),
        ("abc123", False),
        ("ab", False),
        ("this is not a palindrome", False),
        ("привет", False),
        ("not palindrome", False),
        ("test@mail.com", False),
        
        # Особые случаи
        ("", True),  # Пустая строка обычно считается палиндромом
        (" ", True), # Один пробел
        ("   ", True), # Несколько пробелов
    ]
    
    print("🧪 Тестирование функции палиндрома:")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for i, (test_input, expected) in enumerate(test_cases, 1):
        try:
            result = your_function(test_input)
            status = "✅" if result == expected else "❌"
            
            if result == expected:
                passed += 1
                print(f"{status} Тест {i:2d}: '{test_input}' -> {result}")
            else:
                failed += 1
                print(f"{status} Тест {i:2d}: '{test_input}' -> {result} (ожидалось {expected})")
                
        except Exception as e:
            failed += 1
            print(f"❌ Тест {i:2d}: '{test_input}' -> ОШИБКА: {e}")
    
    print("=" * 50)
    print(f"📊 Результат: {passed} ✅ / {failed} ❌")
    print(f"🎯 Успешно: {passed/(passed+failed)*100:.1f}%")

# Дополнительные тесты для нестроковых значений
def test_non_string_cases(your_function):
    """Тестирование на нестроковых значениях"""
    
    non_string_cases = [
        (None, "Error"),
        (12321, "Error"),
        (["a", "b", "a"], "Error"),
        (123, "Error"),
        (3.14, "Error"),
    ]
    
    print("\n🔧 Тестирование нестроковых значений:")
    print("=" * 40)
    
    for i, (test_input, expected) in enumerate(non_string_cases, 1):
        try:
            result = your_function(test_input)
            print(f"⚠️  Тест {i}: {type(test_input).__name__} '{test_input}' -> {result}")
        except Exception as e:
            print(f"✅ Тест {i}: {type(test_input).__name__} '{test_input}' -> Ошибка (ожидалось)")

# Использование:
test_palindrome_function(palendrom)
test_non_string_cases(palendrom)