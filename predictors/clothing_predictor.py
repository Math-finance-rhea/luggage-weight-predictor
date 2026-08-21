# -----------------------------------
# Clothing Weight Predictor
# -----------------------------------
#
# This model uses reference weights
# based on real garment specifications.
#
# It is designed for luggage planning,
# not gram-level measurement.
# -----------------------------------


# ===================================
# REFERENCE WEIGHTS
# ===================================
#
# Values are in kilograms.
#
# Each category contains:
# light / medium / heavy
#
# The ranges are based on observed
# real-world garment product weights.
# ===================================

CLOTHING_WEIGHTS = {

    "tshirt": {
        "light": 0.170,
        "medium": 0.200,
        "heavy": 0.260
    },

    "shorts": {
        "light": 0.230,
        "medium": 0.285,
        "heavy": 0.340
    },

    "jeans": {
        "light": 0.390,
        "medium": 0.415,
        "heavy": 0.455
    },

    "trousers": {
        "light": 0.340,
        "medium": 0.365,
        "heavy": 0.395
    },

    "hoodie": {
        "light": 0.375,
        "medium": 0.495,
        "heavy": 0.520
    }
}


DISPLAY_NAMES = {
    "tshirt": "T-shirt",
    "shorts": "Shorts",
    "jeans": "Jeans",
    "trousers": "Trousers",
    "hoodie": "Hoodie / hooded layer"
}


# ===================================
# INPUT VALIDATION
# ===================================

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
# CHOOSE CLOTHING TYPE
# ===================================

def choose_clothing_type():

    clothing_types = list(
        CLOTHING_WEIGHTS.keys()
    )

    print()
    print("=" * 50)
    print("              Clothing Type")
    print("=" * 50)

    for index, clothing_type in enumerate(
        clothing_types,
        start=1
    ):

        print(
            f"{index}. "
            f"{DISPLAY_NAMES[clothing_type]}"
        )


    while True:

        try:

            choice = int(
                input(
                    "Choose clothing type: "
                )
            )

            if (
                choice < 1
                or
                choice > len(clothing_types)
            ):

                print(
                    "Invalid option."
                )

                continue


            return clothing_types[
                choice - 1
            ]


        except ValueError:

            print(
                "Please enter a number."
            )


# ===================================
# CHOOSE WEIGHT CATEGORY
# ===================================

def choose_weight_category():

    print()
    print("Garment construction:")
    print("1. Light")
    print("2. Medium")
    print("3. Heavy")

    print()
    print(
        "Choose based on fabric thickness "
        "and construction."
    )

    options = {
        "1": "light",
        "2": "medium",
        "3": "heavy"
    }


    while True:

        choice = input(
            "Choose category: "
        )

        if choice in options:

            return options[
                choice
            ]

        print(
            "Invalid option."
        )


# ===================================
# PREDICTION FUNCTION
# ===================================

def predict_clothing_weight(
    clothing_type,
    weight_category,
    quantity=1
):

    single_item_weight = (
        CLOTHING_WEIGHTS[
            clothing_type
        ][
            weight_category
        ]
    )

    total_weight = (
        single_item_weight
        * quantity
    )

    return (
        single_item_weight,
        total_weight
    )


# ===================================
# INTERACTIVE PREDICTOR
# ===================================

def get_clothing_weight():

    clothing_type = (
        choose_clothing_type()
    )

    weight_category = (
        choose_weight_category()
    )

    quantity = get_positive_integer(
        "Quantity: "
    )


    (
        single_weight,
        total_weight
    ) = predict_clothing_weight(
        clothing_type,
        weight_category,
        quantity
    )


    print()
    print("=" * 50)
    print("        Clothing Weight Prediction")
    print("=" * 50)

    print(
        f"Type: "
        f"{DISPLAY_NAMES[clothing_type]}"
    )

    print(
        f"Category: "
        f"{weight_category}"
    )

    print(
        f"Quantity: "
        f"{quantity}"
    )

    print("-" * 50)

    print(
        f"Estimated weight per item: "
        f"{single_weight:.3f} kg"
    )

    print(
        f"Estimated total weight: "
        f"{total_weight:.3f} kg"
    )

    print("-" * 50)

    print(
        "Note: clothing weight varies by "
        "fabric and construction."
    )

    print(
        "This estimate is intended for "
        "luggage planning."
    )

    print("=" * 50)


    return total_weight


# ===================================
# RUN DIRECTLY
# ===================================

if __name__ == "__main__":

    get_clothing_weight()