# ============================================================
# Project: Personal Information Display Program
# Description: Stores and displays personal information using
#              variables, user input, and string formatting.
# ============================================================


def display_welcome():
    """Print a welcome banner when the program starts."""
    print("=" * 50)
    print("   WELCOME TO THE PERSONAL INFO PROGRAM 🙂")
    print("=" * 50)
    print()


def get_non_empty_input(prompt: str, field_name: str) -> str:
    """
    Ask the user for input and validate it is not empty.
    Keeps asking until valid input is provided.
    """
    while True:
        value = input(prompt).strip()  # .strip() removes leading/trailing spaces
        if value:                      # True if the string is not empty
            return value
        else:
            print(f"  ⚠️  {field_name} cannot be empty. Please try again.")


def get_valid_color(prompt: str) -> str:
    """
    Ask for a color and validate it contains only letters.
    Prevents numbers or symbols being entered as a color.
    """
    while True:
        color = input(prompt).strip()
        if not color:
            print("  ⚠️  Color cannot be empty. Please try again.")
        elif not color.replace(" ", "").isalpha():
            # isalpha() checks that every character is a letter
            print("  ⚠️  Please enter a valid color name (letters only).")
        else:
            return color


def main():
    # ── Step 1: Welcome message ──────────────────────────────
    display_welcome()

    # ── Step 2: Static (pre-set) personal information ────────

    # The person's full name — stored as a string
    name = "Pratik Sathe"

    # Age in whole years — stored as an integer
    age = 33

    # City of residence — stored as a string
    city = "Mumbai"

    # Favourite hobby — stored as a string
    hobby = "Cricket"

    # ── Step 3: Dynamic information from user input ───────────

    print("Please answer a couple of quick questions:\n")

    # Ask for favourite food; re-prompt if left blank
    favorite_food = get_non_empty_input(
        "  🍽️  What is your favourite food? ", "Favourite food"
    )

    # Ask for favourite color; validate letters-only
    favorite_color = get_valid_color(
        "  🎨  What is your favourite color? "
    )

    # ── Step 4: Calculations ──────────────────────────────────

    # Convert age from years to months
    age_in_months = age * 12

    # ── Step 5: Format strings for clean display ──────────────

    # .title() capitalises the first letter of every word
    name_formatted   = name.title()
    city_formatted   = city.title()
    food_formatted   = favorite_food.title()
    color_formatted  = favorite_color.title()

    # ── Step 6: Display all information ──────────────────────

    print()
    print("=" * 50)
    print("         📋  YOUR PERSONAL INFORMATION")
    print("=" * 50)

    # Section: Basic Details
    print("\n  👤  BASIC DETAILS")
    print("  " + "-" * 30)
    print(f"  Name    : {name_formatted}")
    print(f"  Age     : {age} years ({age_in_months:,} months)")
    print(f"  City    : {city_formatted}")

    # Section: Interests
    print("\n  🌟  INTERESTS & PREFERENCES")
    print("  " + "-" * 30)
    print(f"  Hobby          : {hobby}")
    print(f"  Favourite Food : {food_formatted}")
    print(f"  Favourite Color: {color_formatted}")

    print()
    print("=" * 50)

    # ── Step 7: Goodbye message ───────────────────────────────
    print(f"\n  👋  Thanks for using the program, {name_formatted.split()[0]}!")
    print("  Have a great day! 🚀")
    print("=" * 50)


# Standard Python entry-point guard:
# Ensures main() only runs when this file is executed directly,
# not when it is imported as a module by another script.
if __name__ == "__main__":
    main()