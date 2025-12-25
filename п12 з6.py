word = input("Введите слово: ")
char_list = list(word)
reversed_list = char_list[::-1]

if char_list == reversed_list:
    print("Это палиндром")
else:
    print("Не палиндром")
