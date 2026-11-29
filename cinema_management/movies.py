
def add_movie(movies):
    print("\n=== ADD MOVIE ===")

    title = input("Enter movie title: ").strip()

    if not title:
        print("Movie title cannot be empty!")
        return

    while True:
        genre = input("Enter movie genre: ").strip()

        if genre:
            break

        print("Genre cannot be empty!")

    while True:
        try:
            duration = int(input("Enter movie duration (minutes): "))

            if duration > 0:
                break

            print("Duration must be positive!")

        except ValueError:
            print("Please enter a valid number!")

    movie_id = 1

    if movies:
        movie_id = max(movie["id"] for movie in movies) + 1

    movie = {
        "id": movie_id,
        "title": title,
        "genre": genre,
        "duration": duration
    }

    movies.append(movie)

    print(f"Movie '{title}' added successfully!")


def show_movies(movies):
    print("\n=== MOVIE LIST ===")

    if not movies:
        print("No movies available.")
        return

    for movie in movies:
        print("--------------------")
        print(f"ID: {movie['id']}")
        print(f"Title: {movie['title']}")
        print(f"Genre: {movie['genre']}")
        print(f"Duration: {movie['duration']} minutes")


def delete_movie(movies):
    print("\n=== DELETE MOVIE ===")

    if not movies:
        print("No movies available.")
        return

    show_movies(movies)

    try:
        movie_id = int(input("Enter movie ID to delete: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print(f"Movie '{movie['title']}' deleted successfully!")
            return

    print("Movie with this ID was not found!")
