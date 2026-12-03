# GLOBAL CONSTANTS
PADDING = 4
DIVIDER = "-"

# Helper function for printing in a table like format for better readability
def get_title_width(movies, padding=PADDING):
    longest_title = max(movies, key=len)
    title_width = len(longest_title) + padding
    return title_width

# Print the total number of movies and all movie titles and their rating
def list_movies(movies):
    title_width = get_title_width(movies)
    print(DIVIDER * (title_width + PADDING))
    print(f"There are {len(movies)} movies in your library.")
    print(DIVIDER * (title_width + PADDING))
    for movie in movies:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")


# Get user input and add movie to dict
def add_movie(movies):
    movie_to_add = input("Enter movie title to add: ")
    if movie_to_add not in movies:
        rating_to_add = float(input("Enter rating for the movie (1-10): "))
        movies[movie_to_add] = rating_to_add
    else:
        print("The movie is already in the library.")



def main():
    # Dictionary to store the movies and the rating
    movies = {
        "The Shawshank Redemption": 9.5,
        "Pulp Fiction": 8.8,
        "The Room": 3.6,
        "The Godfather": 9.2,
        "The Godfather: Part II": 9.0,
        "The Dark Knight": 9.0,
        "12 Angry Men": 8.9,
        "Everything Everywhere All At Once": 8.9,
        "Forrest Gump": 8.8,
        "Star Wars: Episode V": 8.7
    }

    # MENU
    list_movies(movies)


if __name__ == "__main__":
    main()
