import random
import statistics
from operator import itemgetter

import matplotlib.pyplot as plt  # ty: ignore[import-not-found]
from thefuzz import fuzz  # RIP fuzzywzuzzy  # ty: ignore[import-not-found]

# GLOBAL CONSTANTS
PADDING = 4
DIVIDER = "-"
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
GREY = "\033[90m"
PURPLE = "\033[35m"


# Helper function for headlines.
def headline(headline_text, movies):
    title_width = get_title_width(movies)
    print(DIVIDER * (title_width + PADDING))
    print(f"{BOLD}{PURPLE}{headline_text}{RESET}")
    print(DIVIDER * (title_width + PADDING))


def error_msg(error_text):
    print(f"{RED}{error_text}{RESET}")


def input_txt(input_text):
    return input(f"{YELLOW}{input_text}{RESET}")


# Helper function for printing in a table like format for better readability
def get_title_width(movies, padding=PADDING):
    longest_title = max(movies, key=len)
    title_width = len(longest_title) + padding
    return title_width


# Print the total number of movies and all movie titles and their rating
def list_movies(movies):
    title_width = get_title_width(movies)
    headline(f"There are {len(movies)} movies in your library.", movies)
    for movie in movies:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")


# Get user input and add movie to dict
def add_movie(movies):
    headline("Add a movie to your library.", movies)
    movie_to_add = input_txt("Enter movie title to add: ")
    if movie_to_add not in movies:
        rating_to_add = float(input_txt("Enter rating for the movie (1-10): "))
        movies[movie_to_add] = rating_to_add
    else:
        error_msg("The movie is already in the library.")
        # future feature: add update here


# Get user input and delete movie
def delete_movie(movies):
    headline("Delete a movie from your library.", movies)
    movie_to_delete = input_txt("Enter movie title to delete: ")
    if movie_to_delete in movies:
        del movies[movie_to_delete]
        print(f"{GREEN}{movie_to_delete} successfully deleted.{RESET}")
    else:
        error_msg("The movie is not in the library.")


# Update rating of movie in dict
def update_movie(movies):
    movie_to_update = input_txt("Enter movie to update: ")
    headline("Update a movies rating in your library.", movies)
    if movie_to_update in movies:
        rating_to_update = float(input_txt("Enter rating for the movie (1-10): "))
        movies[movie_to_update] = rating_to_update
    else:
        error_msg("The movie is not in the library.")
        # future feature: add add here


# helper fucntion to get best rated movie
def best_movie(movies):
    best_movie = max(movies, key=movies.get)
    best_movies_list = [best_movie]
    for movie in movies:
        if movie != best_movie and movies[movie] == movies[best_movie]:
            best_movies_list.append(movie)
    return best_movies_list


# helper function to get worst rated movie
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
    # Best Movie print
    print("Best Movie:")
    for movie in best_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")
    # Worst Movie print
    print("Worst Movie:")
    for movie in worst_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]:>4.1f}")


# get and print random movie choice
def random_movie(movies):
    movie, rating = random.choice(list(movies.items()))
    headline(
        f"Your {RED}R{YELLOW}a{GREEN}n{BLUE}d{PURPLE}o{RED}m{PURPLE} movie of the day:",
        movies,
    )
    print(f"{movie} - It has a rating of {rating:.1f}.")


# search movie (case-insensitive and fuzzy)
def search_movie(movies):
    title_width = get_title_width(movies)
    headline("Search movies in your library.", movies)
    movie_to_search = input_txt("Enter a part of the movie name: ")
    top_matches = []
    alt_suggestions = []

    for movie in movies:
        if movie_to_search.lower() in movie.lower():
            top_matches.append(f"{movie:<{title_width}}{movies[movie]:>4.1f}")
        else:
            fuzz_score = fuzz.partial_ratio(movie.lower(), movie_to_search.lower())
            if fuzz_score >= 69:
                alt_suggestions.append(f"{movie:<{title_width}}{movies[movie]:>4.1f}")
    if top_matches:
        print("Top Matches:")
        for match in top_matches:
            print(match)
    elif alt_suggestions:
        error_msg("No direct match. Did you mean:")
        for suggestion in alt_suggestions:
            print(suggestion)
    else:
        error_msg("Learn to type you have, young padawan.")


# sort and print movies by rating
def sort_movie(movies):
    title_width = get_title_width(movies)
    headline("Showing movies, sorted by ranking (desc).", movies)
    sorted_movies = sorted(movies.items(), key=itemgetter(1), reverse=True)

    for movie, rating in sorted_movies:
        print(f"{movie:<{title_width}}{rating:>4.1f}")


# create rating histogram and save to disk
def create_rating_histogram(movies):
    plt.hist(list(movies.values()), bins=10, edgecolor="black", color="green")
    plt.xlabel("Ratings")
    plt.ylabel("Number of Movies")
    plt.savefig(f"{input_txt('Enter file name: ')}.png")
    print(f"{GREEN}Histogram saved to disk{RESET}")
    plt.close()


# print the menu
def display_menu(movies):
    headline("MY MOVIE LIBRARY", movies)
    print(f"{GREY}0. Exit{RESET}")
    print("1. List Movies")
    print(f"2. {GREEN}Add{RESET} Movie")
    print(f"3. {RED}Delete{RESET} Movie")
    print(f"4. {YELLOW}Update{RESET} Movie")
    print("5. Statistics of Movies")
    print(f"6. {RED}R{YELLOW}a{GREEN}n{BLUE}d{PURPLE}o{RED}m{RESET} Movie")
    print("7. Search Movie")
    print("8. Sort Movies by rating")
    print("9. Create rating Histogram")


# user selection from menu
def menu_selection(movies):
    # Action Mapping / Dispatch dictionary for the menu
    menu_actions = {
        0: exit,
        1: list_movies,
        2: add_movie,
        3: delete_movie,
        4: update_movie,
        5: movie_stats,
        6: random_movie,
        7: search_movie,
        8: sort_movie,
        9: create_rating_histogram,

    }
    while True:
        display_menu(movies)
        print()
        menu_choice = int(input_txt("Enter a choice (0-9): "))

        selected = menu_actions.get(menu_choice)
        if selected == exit:
            print("Farewell, Sire!")
            break
        elif selected:
            selected(movies)
            print()
            input_txt("Press ENTER to continue...")
        else:
            error_msg("Invalid choice. You shall not pass!")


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
        "Star Wars: Episode V": 8.7,
    }

    menu_selection(movies)


if __name__ == "__main__":
    main()
