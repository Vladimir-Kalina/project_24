import random
word = input()
print(''.join(random.shuffle([i for i in word])))
