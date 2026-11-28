def add_session(sessions, movies, halls):
    if len(movies) == 0:
        print("Нет фильмов. Сначала добавьте фильм.")
        return

    if len(halls) == 0:
        print("Нет залов. Сначала добавьте зал.")
        return

    print("Доступные фильмы:")
    for movie in movies:
        print(movie["id"], "-", movie["title"])

    movie_id = input("Введите ID фильма: ")
    if not movie_id.isdigit():
        print("Ошибка: нужно ввести число.")
        return
    movie_id = int(movie_id)

    movie_found = False
    for movie in movies:
        if movie["id"] == movie_id:
            movie_found = True

    if not movie_found:
        print("Фильм с таким ID не найден.")
        return

    print("Доступные залы:")
    for hall in halls:
        print(hall["id"], "-", hall["name"])

    hall_id = input("Введите ID зала: ")
    if not hall_id.isdigit():
        print("Ошибка: нужно ввести число.")
        return
    hall_id = int(hall_id)

    hall_found = False
    for hall in halls:
        if hall["id"] == hall_id:
            hall_found = True

    if not hall_found:
        print("Зал с таким ID не найден.")
        return

        date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
    if date == "":
        print("Ошибка: дата не может быть пустой.")
        return

    time = input("Введите время (ЧЧ:ММ): ").strip()
    if time == "":
        print("Ошибка: время не может быть пустым.")
        return


    new_session = {
        "id": len(sessions) + 1,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }

    sessions.append(new_session)
    print("Сеанс успешно добавлен!")
def show_sessions(sessions, movies, halls):
    if len(sessions) == 0:
        print("Сеансов пока нет.")
        return

    print("Расписание сеансов:")
    for session in sessions:
        movie_title = "Неизвестный фильм"
        for movie in movies:
            if movie["id"] == session["movie_id"]:
                movie_title = movie["title"]

        hall_name = "Неизвестный зал"
        for hall in halls:
            if hall["id"] == session["hall_id"]:
                hall_name = hall["name"]

        print("ID:", session["id"], "| Фильм:", movie_title, "| Зал:", hall_name, "| Дата:", session["date"], "| Время:", session["time"])
