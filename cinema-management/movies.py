def add_movie(movies):
    name = input("Название фильма: ").strip()
    if name == "":
        print("Ошибка: название фильма не может быть пустым.")
        return

    duration = input("Длительность в минутах: ")
    if not duration.isdigit():
        print("Ошибка: длительность должна быть числом.")
        return
    duration = int(duration)
    if duration <= 0:
        print("Ошибка: длительность должна быть больше нуля.")
        return

    major_genre = input("Жанр фильма: ").strip()
    if major_genre == "":
        print("Ошибка: жанр не может быть пустым.")
        return

    new_id = len(movies) + 1
    if len(movies) > 0:
        new_id = movies[-1]["id"] + 1

    new_movie = {
        "id": new_id,
        "title": name,
        "duration": duration,
        "genre": major_genre
    }

    movies.append(new_movie)
    print("Фильм успешно добавлен!")


def show_movies(movies):
    if len(movies) == 0:
        print("Фильмов пока нет.")
        return

    print("Список фильмов:")
    for movie in movies:
        print("ID:", movie["id"], "| Название:", movie["title"], "| Жанр:", movie["genre"], "| Длительность:", movie["duration"], "мин")


def delete_movie(movies):
    if len(movies) == 0:
        print("Фильмов пока нет.")
        return

    movie_id = input("ID фильма для удаления: ")
    if not movie_id.isdigit():
        print("Ошибка: ID должен быть числом.")
        return
    movie_id = int(movie_id)

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Фильм удалён.")
            return

    print("Фильм с таким ID не найден.")
