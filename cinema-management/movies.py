def add_movie(movies):
    name = input("Название фильма: ")
    duration = int(input("Длительность в минутах: "))
    major_genre = input("Жанр фильма: ")

    return {
        "id": max([movie["id"] for movie in movies]) + 1 if movies else 1,
        "title": name,
        "duration": duration,
        "genre": major_genre
    }


def show_movies(movies):
    if not movies:
        print("Фильмов пока нет")
        return

    for movie in movies:
        print(movie)


def delete_movie(movies):
    movie_id = int(input("ID фильма для удаления: "))

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Фильм удалён")
            return

    print("Фильм не найден")


movies = []

while True:
    print("\n1. Добавить фильм")
    print("2. Показать фильмы")
    print("3. Удалить фильм")
    print("0. Выход")

    choice = input("Выбери действие: ")

    if choice == "1":
        movie = add_movie(movies)
        movies.append(movie)

    elif choice == "2":
        show_movies(movies)

    elif choice == "3":
        delete_movie(movies)

    elif choice == "0":
        break

    else:
        print("Неверный выбор")