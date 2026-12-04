import statistics
import random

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
        # future feature: add update here

# Get user input and delete movie
def delete_movie(movies):
    movie_to_delete = input("Enter movie title to delete: ")
    if movie_to_delete in movies:
        del movies[movie_to_delete]
    else:
        print("The movie is not in the library.")

# Update rating of movie in dict
def update_movie(movies):
    movie_to_update = input("Enter movie to update: ")
    if movie_to_update in movies:
        rating_to_update = float(input("Enter rating for the movie (1-10): "))
        movies[movie_to_update] = rating_to_update
    else:
        print("The movie is not in the library.")
        # future feature: add add here

#get best rated movie
def best_movie(movies):
    best_movie = max(movies, key=movies.get)
    best_movies_list = [best_movie]
    for movie in movies:
        if movie != best_movie and movies[movie] == movies[best_movie]:
            best_movies_list.append(movie)
    return best_movies_list

#get worst rated movie
def worst_movie(movies):
    worst_movie = min(movies, key=movies.get)
    worst_movies_list = [worst_movie]
    for movie in movies:
        if movie != worst_movie and movies[movie] == movies[worst_movie]:
            worst_movies_list.append(movie)
    return worst_movies_list


# Print stats of the movie dict
def movie_stats(movies):
    best_movies_list = best_movie(movies)
    worst_movies_list = worst_movie(movies)
    title_width = get_title_width(movies)
    average_label = "Average Rating:"
    median_label = "Median Rating:"

    print(DIVIDER * (title_width + PADDING))
    print(f"Showing Statistics for {len(movies)} movies.")
    print(DIVIDER * (title_width + PADDING))
    print(f"{average_label:<{title_width}}{sum(movies.values()) / len(movies):>4.1f}")
    print(f"{median_label:<{title_width}}{statistics.median(movies.values()):>4.1f}")
    #Best Movie print
    print("Best Movie:")
    for movie in best_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")
    # Best Movie print
    print("Worst Movie:")
    for movie in worst_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")

# get and print random movie choice
def random_movie(movies):
    movie, rating = random.choice(list(movies.items()))
    print(f"Today's random Movie: {movie}. It has a rating of {rating}. Enjoy!")

#search movie (case-insensitive)

def search_movie(movies):
    title_width = get_title_width(movies)
    movie_to_search = input("Enter a part of the movie name: ")
    for movie, rating in movies.items():
        if movie_to_search.lower() in movie.lower():
            print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")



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
    # add_movie(movies)
    # delete_movie(movies)
    # update_movie(movies)
    movie_stats(movies)
    random_movie(movies)
    search_movie(movies)
    #sort_movie(movies)


if __name__ == "__main__":
    main()
