import statistics
import random
from operator import itemgetter

# GLOBAL CONSTANTS
PADDING = 4
DIVIDER = "-"
SPACER = " "

# Helper function for headlines.
def headline(headline_text, movies):
    title_width = get_title_width(movies)
    print(DIVIDER * (title_width + PADDING))
    print(headline_text)
    print(DIVIDER * (title_width + PADDING))

# Helper function for printing in a table like format for better readability
def get_title_width(movies, padding=PADDING):
    longest_title = max(movies, key=len)
    title_width = len(longest_title) + padding
    return title_width

# Print the total number of movies and all movie titles and their rating
def list_movies(movies):
    headline(f"There are {len(movies)} movies in your library.", movies)
    for movie in movies:
        print(f"{movie:<{get_title_width(movies, PADDING)}}{movies[movie]:>4.1f}")


# Get user input and add movie to dict
def add_movie(movies):
    headline(f"Add a movie to your library.", movies)
    movie_to_add = input("Enter movie title to add: ")
    if movie_to_add not in movies:
        rating_to_add = float(input("Enter rating for the movie (1-10): "))
        movies[movie_to_add] = rating_to_add
    else:
        print("The movie is already in the library.")
        # future feature: add update here

# Get user input and delete movie
def delete_movie(movies):
    headline(f"Delete a movie from your library.", movies)
    movie_to_delete = input("Enter movie title to delete: ")
    if movie_to_delete in movies:
        del movies[movie_to_delete]
    else:
        print("The movie is not in the library.")

# Update rating of movie in dict
def update_movie(movies):
    movie_to_update = input("Enter movie to update: ")
    headline(f"Update a movies rating in your library.", movies)
    if movie_to_update in movies:
        rating_to_update = float(input("Enter rating for the movie (1-10): "))
        movies[movie_to_update] = rating_to_update
    else:
        print("The movie is not in the library.")
        # future feature: add add here

# helper fucntion to get best rated movie
def best_movie(movies):
    best_movie = max(movies, key=movies.get)
    best_movies_list = [best_movie]
    for movie in movies:
        if movie != best_movie and movies[movie] == movies[best_movie]:
            best_movies_list.append(movie)
    return best_movies_list

# helper fucntionget worst rated movie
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

    headline(f"Showing Statistics for {len(movies)} movies.", movies)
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
    headline(f"Your random movie of the day:", movies)
    print(f"{movie} - It has a rating of {rating}.")


# search movie (case-insensitive)
def search_movie(movies):
    title_width = get_title_width(movies)
    headline(f"Search movies in your library.", movies)
    movie_to_search = input("Enter a part of the movie name: ")
    for movie, rating in movies.items():
        if movie_to_search.lower() in movie.lower():
            print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")

# sort and print movies by rating
def sort_movie(movies):
    title_width = get_title_width(movies)
    headline(f"Showing movies, sorted by ranking (desc).", movies)
    sorted_movies = sorted(movies.items(), key=itemgetter(1), reverse=True)

    for movie, rating in sorted_movies:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")

# print the menu
def display_menu(movies):
    headline("MY MOVIE LIBRARY", movies)
    print("1. List Movies")
    print("2. Add Movie")
    print("3. Delete Movie")
    print("4. Update Movie")
    print("5. Statistics of Movies")
    print("6. Random Movie")
    print("7. Search Movie")
    print("8. Sort Movies by rating")

def menu_selection(movies):
    display_menu(movies)
    print(SPACER)
    menu_choice = int(input("Enter a choice (1-8): "))
    if menu_choice == 1:
        list_movies(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 2:
        add_movie(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 3:
        delete_movie(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 4:
        update_movie(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 5:
        movie_stats(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 6:
        random_movie(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 7:
        search_movie(movies)
        print(SPACER)
        menu_selection(movies)
    elif menu_choice == 8:
        sort_movie(movies)
        print(SPACER)
        menu_selection(movies)
    else:
        headline(f"Invalid choice. Try again.")
        menu_selection(movies)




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

    menu_selection(movies)



if __name__ == "__main__":
    main()


