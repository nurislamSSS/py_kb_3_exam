# sessions.py — модуль сеансов


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def ask_id(text):
    value = input(text).strip()
    if not value.isdigit():
        print("Ошибка: ID должен быть целым положительным числом.")
        return None
    return int(value)


def add_session(sessions, movies, halls):
    if len(movies) == 0:
        print("Нельзя создать сеанс: нет ни одного фильма.")
        return
    if len(halls) == 0:
        print("Нельзя создать сеанс: нет ни одного кинозала.")
        return

    print("\nДоступные фильмы:")
    for movie in movies:
        print(f"{movie['id']}. {movie['title']} ({movie['genre']}, {movie['duration']} мин)")

    movie_id = ask_id("Введите ID фильма: ")
    if movie_id is None:
        return
    if find_by_id(movies, movie_id) is None:
        print("Ошибка: фильма с таким ID не существует.")
        return

    print("\nДоступные залы:")
    for hall in halls:
        print(f"{hall['id']}. {hall['name']} ({hall['rows']} рядов по {hall['seats_per_row']} мест)")

    hall_id = ask_id("Введите ID зала: ")
    if hall_id is None:
        return
    if find_by_id(halls, hall_id) is None:
        print("Ошибка: зала с таким ID не существует.")
        return

    date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
    if date == "":
        print("Ошибка: дата не может быть пустой.")
        return

    time = input("Введите время (ЧЧ:ММ): ").strip()
    if time == "":
        print("Ошибка: время не может быть пустым.")
        return

    if len(sessions) == 0:
        new_id = 1
    else:
        new_id = sessions[-1]["id"] + 1

    session = {
        "id": new_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time,
    }
    sessions.append(session)
    print(f"Сеанс успешно создан! ID сеанса: {new_id}")

    def show_sessions(sessions, movies, halls):
        if len(sessions) == 0:
         print("Сеансов пока нет.")
         return

    print("\n == == = РАСПИСАНИЕ СЕАНСОВ == == =")
    for session in sessions:
            movie = find_by_id(movies, session["movie_id"])
            hall = find_by_id(halls, session["hall_id"])

            if movie is None:
                movie_title = "Фильм удалён"
            else:
                movie_title = movie["title"]

                if hall is None:
                    hall_name = "не найден"
                else:
                    hall_name = hall["name"]

                    print(f"[{session['id']} {movie_title} | {hall_name} | "
                    f"{session['date']} | {session['time']}")