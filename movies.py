import datetime
import random
import statistics

import matplotlib.pyplot as plt
from thefuzz import fuzz

import movie_storage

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
    try:  # Preventing Error when file is empty.
        longest_title = max(movies, key=len)
    except ValueError:
        return padding
    title_width = len(longest_title) + padding
    return title_width


def headline(headline_text, movies):
    """
    Helper function for displaying headlines.
    """
    title_width = get_title_width(movies)
    print(DIVIDER * (title_width + RATING_WIDTH + YEAR_WIDTH + PADDING))
    print(f"{BOLD}{PURPLE}{headline_text}{RESET}")
    print(DIVIDER * (title_width + RATING_WIDTH + YEAR_WIDTH + PADDING))


def get_valid_input(prompt, error_text):
    """
    Helper function for getting valid user input depending on context
    """
    while True:
        user_input = input_txt(prompt).strip()
        if user_input:
            return user_input
        else:
            error_msg(error_text)


def get_valid_number(prompt, error_text, number_type, min_value, max_value):
    """
    Helper function for casting user input to number depending on context
    """
    while True:
        user_input = get_valid_input(prompt, error_text).strip()
        try:
            casted_input = number_type(user_input)
        except ValueError:
            error_msg("Please enter a number.")
            continue
        if min_value <= casted_input <= max_value:
            return casted_input
        error_msg(f"Number must be between {min_value} and {max_value}.")


def list_movies():
    """
    Print the total number of movies, movie titles, their rating and their release year.
    """
    movies = movie_storage.get_movies()
    title_width = get_title_width(movies)
    headline(f"There are {len(movies)} movies in your library.", movies)
    print(f"{'NAME':<{title_width}}{'YEAR':<{YEAR_WIDTH}}{'RATING':>{RATING_WIDTH}}")
    for movie in movies:
        print(
            f"{movie:<{title_width}}{movies[movie]['release_year']:<{YEAR_WIDTH}}"
            f"{movies[movie]['rating']:>{RATING_WIDTH}.1f}"
        )


def add_movie():
    """
    Get user input, check if movie is in storage, if not add it to movie_data.json
    """
    movies = movie_storage.get_movies()
    headline("Add a movie to your library.", movies)
    movie_to_add = get_valid_input(
        "Enter movie to add: ", "Please enter a valid movie title."
    )
    if movie_to_add not in movies:
        rating_to_add = get_valid_number(
            "Enter rating for the movie (1-10): ",
            "Please enter a valid rating (1-10)",
            float,
            1,
            10,
        )
        year_to_add = get_valid_number(
            "Enter release year of the movie: ",
            "Please enter a valid release year",
            int,
            1888,
            datetime.datetime.now().year + 1,
        )

        movie_storage.add_movie(movie_to_add, year_to_add, rating_to_add)
        success_msg(f"The movie {movie_to_add} has been added.")
    else:
        error_msg("The movie is already in the library.")


def delete_movie():
    """
    Get user input and delete movie from storage
    """
    movies = movie_storage.get_movies()
    headline("Delete a movie from your library.", movies)
    movie_to_delete = get_valid_input(
        "Enter movie title to delete: ", "Please enter a valid movie title."
    )
    if movie_storage.delete_movie(movie_to_delete):
        success_msg(f"{movie_to_delete} successfully deleted.")
    else:
        error_msg("The movie is not in the library.")


def update_movie():
    """
    Update rating of movie in storage
    """
    movies = movie_storage.get_movies()
    headline("Update a movies rating in your library.", movies)
    movie_to_update = get_valid_input(
        "Enter movie to update: ", "Please enter a valid movie title."
    )
    if movie_to_update in movies:
        rating_to_update = get_valid_number(
            "Enter rating for the movie (1-10): ",
            "Please enter a valid rating (1-10)",
            float,
            1,
            10,
        )

        if movie_storage.update_movie(movie_to_update, rating_to_update):
            success_msg(f"The movie {movie_to_update} has been updated.")
        else:
            error_msg(f"{movie_to_update} is not in the library.")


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


def movie_stats():
    """
    Display stats of the movies from storage
    """
    movies = movie_storage.get_movies()
    if not movies:  # Preventing Error when file is empty.
        error_msg("Please add a movie to library first.")
        return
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


def random_movie():
    """
    get and print random movie choice
    """
    movies = movie_storage.get_movies()
    try:  # Preventing Error when file is empty.
        movie, details = random.choice(list(movies.items()))
    except (IndexError, ValueError):
        error_msg("Please add a movie to library first.")
        return
    headline(
        f"Your {RED}R{YELLOW}a{GREEN}n{BLUE}d{PURPLE}o{RED}m{PURPLE} movie of the day:",
        movies,
    )
    print(f"{movie} - It has a rating of {details['rating']:.1f}.")


def search_movie():
    """
    search movie (case-insensitive and fuzzy)
    """
    movies = movie_storage.get_movies()
    title_width = get_title_width(movies)
    headline("Search movies in your library.", movies)
    movie_to_search = get_valid_input(
        "Enter a part of the movie name: ", "Please enter something to search."
    )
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


def sort_movie():
    """
    sort and print movies by rating
    """
    movies = movie_storage.get_movies()
    title_width = get_title_width(movies)
    headline("Showing movies, sorted by ranking (desc).", movies)
    sorted_movies = sorted(
        movies, key=lambda movie: movies[movie]["rating"], reverse=True
    )

    for movie in sorted_movies:
        print(f"{movie:<{title_width}}{movies[movie]['rating']:>4.1f}")


def create_rating_histogram():
    """
    create rating histogram and save to disk
    """
    movies = movie_storage.get_movies()
    rating_list = []
    for movie in movies:
        rating_list.append(movies[movie]["rating"])
    plt.hist(rating_list, bins=10, edgecolor="black", color="green")
    plt.xlabel("Ratings")
    plt.ylabel("Number of Movies")
    plt.savefig(
        f"{get_valid_input('Enter file name: ', 'Please enter a valid file name.')}.png"
    )
    success_msg("Histogram saved to disk")
    plt.close()


def display_menu():
    """
    print the menu
    """
    movies = movie_storage.get_movies()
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


def menu_selection():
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
        display_menu()
        print()
        menu_choice = get_valid_number(
            "Enter a choice (0-9): ", "Please enter a choice", int, 0, 9
        )

        selected = menu_actions.get(menu_choice)
        if selected == exit:
            print("Bye!")
            break
        if selected:
            selected()
            print()
            input_txt("Press ENTER to continue...")
        else:
            error_msg("Invalid choice. You shall not pass!")


def main():
    menu_selection()


if __name__ == "__main__":
    main()
