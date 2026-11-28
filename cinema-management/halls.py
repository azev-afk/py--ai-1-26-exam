def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if name == "":
        print("Ошибка: название зала не может быть пустым.")
        return

    for hall in halls:
        if hall["name"] == name:
            print("Ошибка: зал с таким названием уже существует.")
            return

    rows = input("Введите количество рядов: ")
    if not rows.isdigit():
        print("Ошибка: количество рядов должно быть числом.")
        return
    rows = int(rows)
    if rows <= 0:
        print("Ошибка: количество рядов должно быть больше нуля.")
        return

    seats_per_row = input("Введите количество мест в ряду: ")
    if not seats_per_row.isdigit():
        print("Ошибка: количество мест должно быть числом.")
        return
    seats_per_row = int(seats_per_row)
    if seats_per_row <= 0:
        print("Ошибка: количество мест должно быть больше нуля.")
        return

    new_hall = {
        "id": len(halls) + 1,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }

    halls.append(new_hall)
    print("Кинозал успешно добавлен!")
def show_halls(halls):
    if len(halls) == 0:
        print("Кинозалов пока нет.")
        return

    print("Список кинозалов:")
    for hall in halls:
        total_seats = hall["rows"] * hall["seats_per_row"]
        print("ID:", hall["id"], "| Название:", hall["name"], 
        "| Рядов:", hall["rows"], "| Мест в ряду:",
         hall["seats_per_row"], "| Всего мест:",
          total_seats)
    