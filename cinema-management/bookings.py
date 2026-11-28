def add_booking(bookings, sessions, halls):
    if len(sessions) == 0:
        print("Нет доступных сеансов. Сначала создайте сеанс.")
        return

    print("Доступные сеансы:")
    for session in sessions:
        print("ID:", session["id"], "| Фильм ID:", session["movie_id"], "| Зал ID:", session["hall_id"], "| Дата:", session["date"], "| Время:", session["time"])

    session_id = input("Введите ID сеанса: ")
    if not session_id.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    session_id = int(session_id)

    selected_session = None
    for session in sessions:
        if session["id"] == session_id:
            selected_session = session

    if selected_session is None:
        print("Сеанс с таким ID не найден.")
        return

    customer_name = input("Введите имя клиента: ").strip()
    if customer_name == "":
        print("Ошибка: имя клиента не может быть пустым.")
        return

    selected_hall = None
    for hall in halls:
        if hall["id"] == selected_session["hall_id"]:
            selected_hall = hall

    if selected_hall is None:
        print("Ошибка: зал для этого сеанса не найден.")
        return

    print("В этом зале рядов:", selected_hall["rows"], ", мест в ряду:", selected_hall["seats_per_row"])

    row = input("Введите номер ряда: ")
    if not row.isdigit():
        print("Ошибка: ряд должен быть числом.")
        return
    row = int(row)

    seat = input("Введите номер места: ")
    if not seat.isdigit():
        print("Ошибка: место должно быть числом.")
        return
    seat = int(seat)

    if row < 1 or row > selected_hall["rows"] or seat < 1 or seat > selected_hall["seats_per_row"]:
        print("Ошибка: такого ряда или места нет в этом зале.")
        return

    for booking in bookings:
        if booking["session_id"] == session_id and booking["row"] == row and booking["seat"] == seat:
            print("Ошибка: это место уже забронировано на данный сеанс.")
            return

    new_booking = {
        "id": len(bookings) + 1,
        "session_id": session_id,
        "customer_name": customer_name,
        "row": row,
        "seat": seat
    }

    bookings.append(new_booking)
    print("Место успешно забронировано!")
def show_bookings(bookings, sessions):
    if len(bookings) == 0:
        print("Бронирований пока нет.")
        return

    print("Список бронирований:")
    for booking in bookings:
        session_info = "Неизвестный сеанс"
        for session in sessions:
            if session["id"] == booking["session_id"]:
                session_info = session["date"] + " в " + session["time"]

        print("ID:", booking["id"], "| Клиент:", booking["customer_name"], "| Сеанс:", session_info, "| Ряд:", booking["row"], "| Место:", booking["seat"])
def cancel_booking(bookings):
    if len(bookings) == 0:
        print("Бронирований пока нет.")
        return

    booking_id = input("Введите ID бронирования для отмены: ")
    if not booking_id.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    booking_id = int(booking_id)

    for booking in bookings:
        if booking["id"] == booking_id:
            bookings.remove(booking)
            print("Бронирование успешно отменено!")
            return

    print("Бронирование с таким ID не найдено.")
