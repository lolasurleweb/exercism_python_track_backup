"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 0

def bake_time_remaining(elapsed_bake_time: int):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """

    remaining_bake_time = EXPECTED_BAKE_TIME - elapsed_bake_time
    return remaining_bake_time


def preparation_time_in_minutes(num_of_layers: int):
    """Calculate the total preparation time.

    Parameters:
        num_of_layers (int): The number of layers of the lasagna.

    Returns:
        int: The total preparation time derived from 'PREPARATION_TIME' and num_of_layers.

    Function that takes the number of layers the lasagna has as an argument and returns
    the total preparation time of that lasagna in minutes based on the 'PREPARATION_TIME'
    and num_of_layers.
    """
    
    total_preparation_time = PREPARATION_TIME + (2 * num_of_layers)
    return total_preparation_time
    

#TODO (student): define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(num_of_layers: int, elapsed_bake_time: int):
    """Calculate the time that has elapsed cooking.

    Parameters:
        num_of_layers (int): The number of layers of the lasagna,
        elapsed_bake_time (int): The amount of minutes the lasagna
        has spent in the oven baking already.

    Returns:
        int: The total elapsed time in minutes based on the total
        preparation time and the elapsed bake time.

    Function that takes the number of layers the lasagna has and the total
    elapsed bake time as an argument and returns the total elapsed time spent
    cooking in minutes.
    """
    
    elapsed_time = preparation_time_in_minutes(num_of_layers) + elapsed_bake_time
    return elapsed_time

