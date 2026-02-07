arr = []
const = ('dev', 'prod', 'release', 'beta', 'alpha')
json = {}
not_sort_arr = {1, 122, 1, 43, 42, 78}

print ('Введите номер структуры данных, которую хотите изменить:')
print ('1) Список (массив)')
print ('2) Кортеж (константный массив-список)')
print ('3) Словарь (аналог JSON)')
print ('4) Множество (неупорядоченный массив с большей скоростью работы)')

argument = int(input())

def switch_case_arr():
    while True:
        print('Введите длину нужного массива')
        arr_lentgh = int(input())

        while len(arr) != arr_lentgh:
            arr.append(int(input()))
        print(arr, ' Если хотите продолжить напишите Да.')
        pr_1 = input()

        if pr_1 == 'Да':
            print('Очистить текущий массив?')
            pr_2 = input()

            if pr_2 == 'Да':
                arr.clear()
                switch_case_arr()
            else:
                switch_case_arr()
        else:
            print('Напишите еще одно слово и тогда произойдет выход из программы.')
            pr_3 = input()

            if pr_3 == 'Да':
                switch_case_arr()
            else:
                break
        
def switch_case_const():
    while True:
        print('Введите длину нужного картежа')
        arr_lentgh = int(input())

        print ('Ах да, совсем забыл, ты не можешь менять в картежах ничего.')
        print ('Только через скрипты напрямую!')
        break

def switch_case_json():
    while True:
        print('Введите длину словаря')
        json_lentgh = int(input())

        for i in range(json_lentgh):
            key = input('Введите ключ: ')
            value = input('Введите значение: ')
            json[key] = value
        print(json, ' Если хотите продолжить напишите Да.')
        pr_1 = input()

        if pr_1 == 'Да':
            print('Очистить текущий словарь?')
            pr_2 = input()

            if pr_2 == 'Да':
                json.clear()
                switch_case_json()
            else:
                switch_case_json()
        else:
            print('Напишите еще одно слово и тогда произойдет выход из программы.')
            pr_3 = input()

            if pr_3 == 'Да':
                switch_case_json()
            else:
                break

if argument == 1:
    switch_case_arr()
if argument == 2:
    switch_case_const()
if argument == 3:
    switch_case_json()


else:
    print ('Структуры с таким номером нет!')



