word_value = input()
ferst_string = input() + 'запретилбукву'

rule_set = set(ferst_string)
rule_list = sorted(rule_set)
string_value = f'{word_value} запретил букву '

for char in rule_list:
    print(string_value + char)
    string_value = string_value.replace(char, '').lstrip()
    string_value = " ".join(string_value.split())