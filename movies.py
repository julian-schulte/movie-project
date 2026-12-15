import random
import statistics

import matplotlib.pyplot as plt
from thefuzz import fuzz

# Disclaimer: Part 1 was not rated when I did Part 2.


# FORMATTING
PADDING = 4
DIVIDER = "-"
YEAR_WIDTH = 8
RATING_WIDTH = 8

# COLORS
RESET = "\033[0m"
BOLD = "\033[1m"
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
GREY = "\033[90m"
PURPLE = "\033[35m"


def headline(headline_text, movies):
    """
    Helper function for displaying headlines.
    """
    title_width = get_title_width(movies)
    print(DIVIDER * (title_width + RATING_WIDTH + YEAR_WIDTH + PADDING))
    print(f"{BOLD}{PURPLE}{headline_text}{RESET}")
    print(DIVIDER * (title_width + RATING_WIDTH + YEAR_WIDTH + PADDING))


def error_msg(error_text):
    print(f"{RED}{error_text}{RESET}")


def success_msg(success_text):
    print(f"{GREEN}{success_text}{RESET}")


def input_txt(input_text):
    return input(f"{YELLOW}{input_text}{RESET}")


def get_title_width(movies, padding=PADDING):
    """
    Helper function for printing in a table like format for better readability
    """
    longest_title = max(movies, key=len)
    title_width = len(longest_title) + padding
    return title_width


def list_movies(movies):
    """
    Print the total number of movies, movie titles, their rating and their release year.
    """
    title_width = get_title_width(movies)
    headline(f"There are {len(movies)} movies in your library.", movies)
    print(f"{'NAME':<{title_width}}{'YEAR':<{YEAR_WIDTH}}{'RATING':>{RATING_WIDTH}}")
    for movie in movies:
        print(
            f"{movie:<{title_width}}{movies[movie]['release_year']:<{YEAR_WIDTH}}"
            f"{movies[movie]['rating']:>{RATING_WIDTH}.1f}"
        )


def add_movie(movies):
    """
    Get user input and add movie to dict
    """
    headline("Add a movie to your library.", movies)
    movie_to_add = input_txt("Enter movie title to add: ")
    if movie_to_add not in movies:
        rating_to_add = float(input_txt("Enter rating for the movie (1-10): "))
        year_to_add = int(input_txt("Enter release year of the movie: "))
        movies[movie_to_add] = {"rating": rating_to_add, "release_year": year_to_add}
        success_msg(f"The movie {movie_to_add} has been added.")
    else:
        error_msg("The movie is already in the library.")
        # future feature: add update here


def delete_movie(movies):
    """
    Get user input and delete movie
    """
    headline("Delete a movie from your library.", movies)
    movie_to_delete = input_txt("Enter movie title to delete: ")
    if movie_to_delete in movies:
        del movies[movie_to_delete]
        success_msg("{movie_to_delete} successfully deleted.")
    else:
        error_msg("The movie is not in the library.")


def update_movie(movies):
    """
    Update rating of movie in dict
    """
    movie_to_update = input_txt("Enter movie to update: ")
    headline("Update a movies rating in your library.", movies)
    if movie_to_update in movies and len(movie_to_update) > 0:
        rating_to_update = float(input_txt("Enter rating for the movie (1-10): "))
        movies[movie_to_update].update({"rating": rating_to_update})
        success_msg(f"The movie {movie_to_update} has been updated.")
    else:
        error_msg(f"{movie_to_update} is not in the library.")
        # future feature: add add here


def get_best_or_worst_movie(movies, selector):
    """
    helper function to get best or worst rated movie depending on selector
    """
    best_or_worst_movie = selector(
        movies, key=lambda movie_title: movies[movie_title]["rating"]
    )
    best_or_worst_movies_list = [best_or_worst_movie]
    for movie in movies:
        if (
            movie != best_or_worst_movie
            and movies[movie]["rating"] == movies[best_or_worst_movie]["rating"]
        ):
            best_or_worst_movies_list.append(movie)
    return best_or_worst_movies_list


def movie_stats(movies):
    """
    Print stats of the movie dict
    """
    best_movies_list = get_best_or_worst_movie(movies, max)
    worst_movies_list = get_best_or_worst_movie(movies, min)
    title_width = get_title_width(movies)
    average_label = "Average Rating:"
    median_label = "Median Rating:"
    rating_list = []
    for movie in movies:
        rating_list.append(movies[movie]["rating"])

    headline(f"Showing Statistics for {len(movies)} movies.", movies)
    print(f"{average_label:<{title_width}}{sum(rating_list) / len(rating_list):>4.1f}")
    print(f"{median_label:<{title_width}}{statistics.median(rating_list):>4.1f}")
    print("Top rated Movie:")
    for movie in best_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}")
    print("Worst Movie:")
    for movie in worst_movies_list:
        print(f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}")


def random_movie(movies):
    """
    get and print random movie choice
    """
    movie, details = random.choice(list(movies.items()))
    headline(
        f"Your {RED}R{YELLOW}a{GREEN}n{BLUE}d{PURPLE}o{RED}m{PURPLE} movie of the day:",
        movies,
    )
    print(f"{movie} - It has a rating of {details['rating']:.1f}.")


def search_movie(movies):
    """
    search movie (case-insensitive and fuzzy)
    """
    title_width = get_title_width(movies)
    headline("Search movies in your library.", movies)
    movie_to_search = input_txt("Enter a part of the movie name: ")
    top_matches = []
    alt_suggestions = []

    for movie in movies:
        if movie_to_search.lower() in movie.lower():
            top_matches.append(f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}")
        else:
            fuzz_rating = fuzz.partial_ratio(movie.lower(), movie_to_search.lower())
            if fuzz_rating >= 69:
                alt_suggestions.append(
                    f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}"
                )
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


def sort_movie(movies):
    """
    sort and print movies by rating
    """
    title_width = get_title_width(movies)
    headline("Showing movies, sorted by ranking (desc).", movies)
    sorted_movies = sorted(
        movies, key=lambda movie: movies[movie]["rating"], reverse=True
    )

    for movie in sorted_movies:
        print(f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}")


def create_rating_histogram(movies):
    """
    create rating histogram and save to disk
    """
    rating_list = []
    for movie in movies:
        rating_list.append(movies[movie]["rating"])
    plt.hist(rating_list, bins=10, edgecolor="black", color="green")
    plt.xlabel("Ratings")
    plt.ylabel("Number of Movies")
    plt.savefig(f"{input_txt('Enter file name: ')}.png")
    success_msg("Histogram saved to disk")
    plt.close()


def display_menu(movies):
    """
    print the menu
    """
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


def menu_selection(movies):
    """
    user selection from menu
    """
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
            print("Bye!")
            break
        if selected:
            selected(movies)
            print()
            input_txt("Press ENTER to continue...")
        else:
            error_msg("Invalid choice. You shall not pass!")


def main():
    """
    Dictionary to store the movies and the rating
    """
    movies = {
        "The Shawshank Redemption": {"rating": 9.5, "release_year": 1999},
        "Pulp Fiction": {"rating": 8.8, "release_year": 1999},
        "The Room": {"rating": 3.6, "release_year": 1999},
        "The Godfather": {"rating": 9.2, "release_year": 1999},
        "The Godfather: Part II": {"rating": 9.0, "release_year": 1999},
        "The Dark Knight": {"rating": 9.0, "release_year": 1999},
        "12 Angry Men": {"rating": 8.9, "release_year": 1999},
        "Everything Everywhere All At Once": {"rating": 8.9, "release_year": 1999},
        "Forrest Gump": {"rating": 8.8, "release_year": 1999},
        "Star Wars: Episode V": {"rating": 8.7, "release_year": 1999},
    }

    menu_selection(movies)


if __name__ == "__main__":
    main()
