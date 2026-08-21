# -----------------------------------
# Shoes Weight Predictor
# -----------------------------------
#
# Reference-based shoe weight model.
#
# The model uses shoe type and main
# material / construction category.
#
# All weights represent a PAIR of
# shoes in kilograms.
#
# This predictor is designed for
# luggage planning, not gram-level
# measurement.
# -----------------------------------


# ===================================
# REFERENCE WEIGHT TABLE
# ===================================

SHOE_WEIGHTS = {

    "running_shoes": {
        "mesh_textile": 0.590,
        "synthetic": 0.620,
        "mixed": 0.650
    },

    "sneakers": {
        "mesh_textile": 0.600,
        "synthetic": 0.700,
        "leather_suede": 0.800,
        "mixed": 0.720
    },

    "formal_shoes": {
        "synthetic": 0.700,
        "leather_suede": 0.850,
        "mixed": 0.780
    },

    "sandals": {
        "synthetic": 0.350,
        "leather_suede": 0.450,
        "mixed": 0.400
    },

    "hiking_shoes": {
        "mesh_textile": 0.650,
        "synthetic": 0.720,
        "mixed": 0.760
    },

    "boots": {
        "synthetic": 0.900,
        "leather_suede": 1.100,
        "mixed": 1.000
    }
}


# ===================================
# DISPLAY NAMES
# ===================================

SHOE_NAMES = {
    "running_shoes": "Running shoes",
    "sneakers": "Casual sneakers",
    "formal_shoes": "Formal shoes",
    "sandals": "Sandals",
    "hiking_shoes": "Hiking shoes",
    "boots": "Boots"
}


MATERIAL_NAMES = {
    "mesh_textile": "Mesh / textile",
    "synthetic": "Synthetic",
    "leather_suede": "Leather / suede",
    "mixed": "Mixed materials"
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
# CHOOSE SHOE TYPE
# ===================================

def choose_shoe_type():

    shoe_types = list(
        SHOE_WEIGHTS.keys()
    )

    print()
    print("=" * 50)
    print("                 Shoe Type")
    print("=" * 50)

    for index, shoe_type in enumerate(
        shoe_types,
        start=1
    ):

        print(
            f"{index}. "
            f"{SHOE_NAMES[shoe_type]}"
        )


    while True:

        try:

            choice = int(
                input(
                    "Choose shoe type: "
                )
            )

            if (
                choice < 1
                or
                choice > len(shoe_types)
            ):

                print(
                    "Invalid option."
                )

                continue


            return shoe_types[
                choice - 1
            ]


        except ValueError:

            print(
                "Please enter a number."
            )


# ===================================
# CHOOSE MATERIAL
# ===================================

def choose_material(
    shoe_type
):

    available_materials = list(
        SHOE_WEIGHTS[
            shoe_type
        ].keys()
    )

    print()
    print("=" * 50)
    print("          Main Material / Build")
    print("=" * 50)


    for index, material in enumerate(
        available_materials,
        start=1
    ):

        print(
            f"{index}. "
            f"{MATERIAL_NAMES[material]}"
        )


    while True:

        try:

            choice = int(
                input(
                    "Choose material: "
                )
            )

            if (
                choice < 1
                or
                choice > len(
                    available_materials
                )
            ):

                print(
                    "Invalid option."
                )

                continue


            return available_materials[
                choice - 1
            ]


        except ValueError:

            print(
                "Please enter a number."
            )


# ===================================
# PREDICTION FUNCTION
# ===================================

def predict_shoes_weight(
    shoe_type,
    material,
    quantity=1
):

    pair_weight = (
        SHOE_WEIGHTS[
            shoe_type
        ][
            material
        ]
    )

    total_weight = (
        pair_weight
        * quantity
    )

    return (
        pair_weight,
        total_weight
    )


# ===================================
# INTERACTIVE PREDICTOR
# ===================================

def get_shoes_weight():

    shoe_type = (
        choose_shoe_type()
    )

    material = (
        choose_material(
            shoe_type
        )
    )

    quantity = get_positive_integer(
        "Number of pairs: "
    )


    (
        pair_weight,
        total_weight
    ) = predict_shoes_weight(
        shoe_type,
        material,
        quantity
    )


    print()
    print("=" * 50)
    print("          Shoes Weight Prediction")
    print("=" * 50)

    print(
        f"Type: "
        f"{SHOE_NAMES[shoe_type]}"
    )

    print(
        f"Material / build: "
        f"{MATERIAL_NAMES[material]}"
    )

    print(
        f"Number of pairs: "
        f"{quantity}"
    )

    print("-" * 50)

    print(
        f"Estimated weight per pair: "
        f"{pair_weight:.3f} kg"
    )

    print(
        f"Estimated total weight: "
        f"{total_weight:.3f} kg"
    )

    print("-" * 50)

    print(
        "Reference-based estimate."
    )

    print(
        "Actual shoe weight can vary "
        "with size, sole and construction."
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

    get_shoes_weight()