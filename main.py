#---МЕНЮ---
menu = ["1. Ввести данные студента", "2. Добавить оценку", "3. Показать все оценки", "4. Рассчитать итоговый результат", "5. Выход"]
for item in menu:
    print(item)

#---ФУНКЦИОНАЛЬНОСТЬ---
grades = []
isSucced = False
name = ""
age = 0
grade = 0.0
while True:
    action = int(input("Выберите действие (1-5): "))
    if action == 1:
        name = input("Введите имя студента: ")
        age = int(input("Введите возраст студента: "))
        if name != " " and 0 < age < 100:
            print("Данные студента успешно введены.")
            isSucced = True
        else:
            print("Ошибка: имя не должно быть пустым, а возраст должен быть от 1 до 99.")

    if action == 2:
        if isSucced:
            grade = float(input("Введите оценку студента: "))
            if 0 <= grade <= 100:
                grades.append(grade)
                print("Оценка успешно добавлена.")
            else:
                print("Ошибка: оценка должна быть от 0 до 100.")
        else:
            print("Ошибка: сначала введите данные студента.")
    if action == 3:
        if isSucced:
            if grades:
                print(f"Все оценки студента {name}:")
                for g in grades:
                    print(g)
            else:
                print("Оценки отсутствуют.")
        else:
            print("Ошибка: сначала введите данные студента.")
    if action == 4:
        if isSucced:
            if grades:
                average = sum(grades) / len(grades)
                print(f"Итоговый результат студента {name}: {average:.2f}")
            else:
                print("Ошибка: оценки отсутствуют.")
        else:
            print("Ошибка: сначала введите данные студента.")
    if action == 5:
        print("Выход из программы.")
        break #Либо exit()
