from predictors.book_predictor import (
    predict_standard_book,
    predict_picture_book
)

from predictors.clothing_predictor import (
    get_clothing_weight
)

from predictors.shoes_predictor import (
    get_shoes_weight
)

from predictors.electronics_predictor import (
    get_electronics_weight
)


# ===================================
# INPUT VALIDATION
# ===================================

def get_valid_weight(prompt):

    while True:

        try:

            value = float(
                input(prompt)
            )

            if value <= 0:

                print(
                    "Value must be greater than 0."
                )

                continue

            return value

        except ValueError:

            print(
                "Invalid input. "
                "Please enter a number."
            )


def get_positive_integer(prompt):

    while True:

        try:

            value = int(
                input(prompt)
            )

            if value <= 0:

                print(
                    "Value must be greater than 0."
                )

                continue

            return value

        except ValueError:

            print(
                "Invalid input. "
                "Please enter a whole number."
            )


# ===================================
# BAGGAGE LIMIT
# ===================================

def choose_baggage_limit():

    print()
    print("=" * 55)
    print("              Baggage Allowance")
    print("=" * 55)

    print("1. 20 kg")
    print("2. 23 kg")
    print("3. 25 kg")
    print("4. 30 kg")
    print("5. 32 kg")
    print("6. Custom limit")

    options = {
        "1": 20,
        "2": 23,
        "3": 25,
        "4": 30,
        "5": 32
    }


    while True:

        choice = input(
            "Choose baggage allowance: "
        )


        if choice in options:

            return options[
                choice
            ]


        elif choice == "6":

            return get_valid_weight(
                "Enter baggage limit (kg): "
            )


        else:

            print(
                "Invalid option. "
                "Please choose 1-6."
            )


# ===================================
# UNIQUE ITEM NAME
# ===================================

def create_unique_name(
    base_name,
    luggage
):

    if base_name not in luggage:

        return base_name


    number = 2


    while (
        f"{base_name}_{number}"
        in luggage
    ):

        number += 1


    return (
        f"{base_name}_{number}"
    )


# ===================================
# BOOK WEIGHT PREDICTOR
# ===================================

def get_book_weight():

    print()
    print("=" * 55)
    print("            Book Weight Prediction")
    print("=" * 55)

    print("1. Standard paperback / novel")
    print("2. Picture book")

    book_type = input(
        "Choose book type: "
    )


    pages = get_positive_integer(
        "Number of pages: "
    )


    width_mm = get_valid_weight(
        "Book width (mm): "
    )


    height_mm = get_valid_weight(
        "Book height (mm): "
    )


    width = (
        width_mm / 1000
    )


    height = (
        height_mm / 1000
    )


    # -----------------------------------
    # STANDARD PAPERBACK
    # -----------------------------------

    if book_type == "1":

        predicted_weight = (
            predict_standard_book(
                pages,
                width,
                height
            )
        )


        print()

        print(
            f"Predicted standard book weight: "
            f"{predicted_weight:.3f} kg"
        )


        return predicted_weight


    # -----------------------------------
    # PICTURE BOOK
    # -----------------------------------

    elif book_type == "2":

        thickness_mm = get_valid_weight(
            "Book thickness (mm): "
        )


        predicted_weight = (
            predict_picture_book(
                pages,
                width,
                height,
                thickness_mm
            )
        )


        print()

        print(
            f"Predicted picture-book weight: "
            f"{predicted_weight:.3f} kg"
        )


        return predicted_weight


    else:

        print(
            "Invalid book type."
        )

        return None


# ===================================
# DISPLAY CURRENT LUGGAGE
# ===================================

def show_current_luggage(
    luggage,
    limit
):

    print()
    print("=" * 55)
    print("                Current Luggage")
    print("=" * 55)


    if len(luggage) == 0:

        print(
            "No items packed."
        )


    else:

        for (
            item,
            weight
        ) in luggage.items():

            print(
                f"{item}: "
                f"{weight:.3f} kg"
            )


    total = sum(
        luggage.values()
    )


    remaining = (
        limit - total
    )


    print("-" * 55)


    print(
        f"Baggage limit: "
        f"{limit:.3f} kg"
    )


    print(
        f"Current total weight: "
        f"{total:.3f} kg"
    )


    if remaining >= 0:

        print(
            f"Remaining allowance: "
            f"{remaining:.3f} kg"
        )


    else:

        print(
            f"Overweight by: "
            f"{-remaining:.3f} kg"
        )


    percentage_used = (
        total
        / limit
        * 100
    )


    print(
        f"Allowance used: "
        f"{percentage_used:.1f}%"
    )


    print("=" * 55)


# ===================================
# PROGRAM START
# ===================================

print()
print("=" * 55)
print("            Luggage Weight Predictor")
print("=" * 55)


limit = (
    choose_baggage_limit()
)


luggage = {}


print()

print(
    f"Selected baggage limit: "
    f"{limit:.3f} kg"
)


# ===================================
# MAIN MENU
# ===================================

while True:

    print()
    print("=" * 55)
    print("                    Menu")
    print("=" * 55)

    print("1. Add item")
    print("2. Change item weight")
    print("3. Remove item")
    print("4. Show luggage")
    print("5. Change baggage limit")
    print("6. Finish")


    choice = input(
        "Choose an option: "
    )


    # ===================================
    # OPTION 1
    # ADD ITEM
    # ===================================

    if choice == "1":

        print()
        print("=" * 55)
        print("                 Item Category")
        print("=" * 55)

        print("1. Book")
        print("2. Clothing")
        print("3. Shoes")
        print("4. Electronics")
        print("5. Other item")


        category = input(
            "Choose category: "
        )


        # -----------------------------------
        # BOOK
        # -----------------------------------

        if category == "1":

            weight = (
                get_book_weight()
            )


            if weight is None:

                print(
                    "Book could not be added."
                )

                continue


            item_name = (
                create_unique_name(
                    "book",
                    luggage
                )
            )


            luggage[
                item_name
            ] = weight


            print()

            print(
                f"{item_name} added at "
                f"predicted weight "
                f"{weight:.3f} kg."
            )


        # -----------------------------------
        # CLOTHING
        # -----------------------------------

        elif category == "2":

            print()

            weight = (
                get_clothing_weight()
            )


            item_name = (
                create_unique_name(
                    "clothing",
                    luggage
                )
            )


            luggage[
                item_name
            ] = weight


            print()

            print(
                f"{item_name} added at "
                f"predicted weight "
                f"{weight:.3f} kg."
            )


        # -----------------------------------
        # SHOES
        # -----------------------------------

        elif category == "3":

            print()

            weight = (
                get_shoes_weight()
            )


            item_name = (
                create_unique_name(
                    "shoes",
                    luggage
                )
            )


            luggage[
                item_name
            ] = weight


            print()

            print(
                f"{item_name} added at "
                f"predicted weight "
                f"{weight:.3f} kg."
            )


        # -----------------------------------
        # ELECTRONICS
        # -----------------------------------

        elif category == "4":

            print()

            weight = (
                get_electronics_weight()
            )


            item_name = (
                create_unique_name(
                    "electronics",
                    luggage
                )
            )


            luggage[
                item_name
            ] = weight


            print()

            print(
                f"{item_name} added at "
                f"predicted weight "
                f"{weight:.3f} kg."
            )


        # -----------------------------------
        # OTHER ITEM
        # -----------------------------------

        elif category == "5":

            print()

            item = input(
                "Enter item name: "
            ).strip().lower()


            if item == "":

                print(
                    "Item name cannot be empty."
                )

                continue


            weight = get_valid_weight(
                "Weight (kg): "
            )


            item_name = (
                create_unique_name(
                    item,
                    luggage
                )
            )


            luggage[
                item_name
            ] = weight


            print()

            print(
                f"{item_name} added at "
                f"{weight:.3f} kg."
            )


        else:

            print(
                "Invalid category."
            )


    # ===================================
    # OPTION 2
    # CHANGE ITEM WEIGHT
    # ===================================

    elif choice == "2":

        print()


        if len(luggage) == 0:

            print(
                "No items in luggage."
            )

            continue


        print(
            "Current items:"
        )


        for (
            item,
            weight
        ) in luggage.items():

            print(
                f"- {item}: "
                f"{weight:.3f} kg"
            )


        print()


        item_to_change = input(
            "Which item would you like to change? "
        ).strip().lower()


        if item_to_change in luggage:

            new_weight = get_valid_weight(
                "New weight (kg): "
            )


            luggage[
                item_to_change
            ] = new_weight


            print(
                f"{item_to_change} "
                f"updated to "
                f"{new_weight:.3f} kg."
            )


        else:

            print(
                "Item not found."
            )


    # ===================================
    # OPTION 3
    # REMOVE ITEM
    # ===================================

    elif choice == "3":

        print()


        if len(luggage) == 0:

            print(
                "No items in luggage."
            )

            continue


        print(
            "Current items:"
        )


        for (
            item,
            weight
        ) in luggage.items():

            print(
                f"- {item}: "
                f"{weight:.3f} kg"
            )


        print()


        item_to_remove = input(
            "Which item would you like to remove? "
        ).strip().lower()


        if item_to_remove in luggage:

            removed_weight = (
                luggage.pop(
                    item_to_remove
                )
            )


            print(
                f"{item_to_remove} removed "
                f"({removed_weight:.3f} kg)."
            )


        else:

            print(
                "Item not found."
            )


    # ===================================
    # OPTION 4
    # SHOW LUGGAGE
    # ===================================

    elif choice == "4":

        show_current_luggage(
            luggage,
            limit
        )


    # ===================================
    # OPTION 5
    # CHANGE BAGGAGE LIMIT
    # ===================================

    elif choice == "5":

        old_limit = limit


        limit = (
            choose_baggage_limit()
        )


        print()

        print(
            f"Baggage limit changed from "
            f"{old_limit:.3f} kg "
            f"to {limit:.3f} kg."
        )


        total = sum(
            luggage.values()
        )


        remaining = (
            limit - total
        )


        if remaining >= 0:

            print(
                f"Current remaining allowance: "
                f"{remaining:.3f} kg"
            )


        else:

            print(
                f"Current luggage is overweight by "
                f"{-remaining:.3f} kg."
            )


    # ===================================
    # OPTION 6
    # FINISH
    # ===================================

    elif choice == "6":

        break


    # ===================================
    # INVALID MENU OPTION
    # ===================================

    else:

        print(
            "Invalid option. "
            "Please choose 1-6."
        )


# ===================================
# FINAL SUMMARY
# ===================================

print()
print("=" * 55)
print("              Final Luggage Summary")
print("=" * 55)


if len(luggage) == 0:

    print(
        "No items packed."
    )


else:

    for (
        item,
        weight
    ) in luggage.items():

        print(
            f"{item}: "
            f"{weight:.3f} kg"
        )


total = sum(
    luggage.values()
)


remaining = (
    limit - total
)


percentage_used = (
    total
    / limit
    * 100
)


print("-" * 55)


print(
    f"Baggage limit: "
    f"{limit:.3f} kg"
)


print(
    f"Total luggage weight: "
    f"{total:.3f} kg"
)


if remaining >= 0:

    print(
        f"Remaining allowance: "
        f"{remaining:.3f} kg"
    )


else:

    print(
        f"Overweight by: "
        f"{-remaining:.3f} kg"
    )


print(
    f"Allowance used: "
    f"{percentage_used:.1f}%"
)


print("=" * 55)

print(
    "Program finished."
)