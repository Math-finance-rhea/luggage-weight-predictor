# -----------------------------------
# Electronics Weight Predictor
# -----------------------------------
#
# Reference-based electronics model.
#
# Weights are intended for luggage
# planning rather than exact weighing.
#
# All weights are in kilograms.
# -----------------------------------


# ===================================
# REFERENCE WEIGHTS
# ===================================

ELECTRONICS_WEIGHTS = {

    "laptop": {
        "small": 1.23,
        "large": 1.51
    },

    "tablet": {
        "small": 0.464,
        "large": 0.616
    },

    "phone": {
        "standard": 0.190,
        "large": 0.225
    },

    "ereader": {
        "standard": 0.210
    },

    "camera": {
        "compact": 0.300,
        "mirrorless": 0.650
    },

    "power_bank": {
        "small": 0.200,
        "medium": 0.350,
        "large": 0.500
    },

    "charger": {
        "small": 0.100,
        "laptop": 0.250
    }
}


# ===================================
# DISPLAY NAMES
# ===================================

DEVICE_NAMES = {
    "laptop": "Laptop",
    "tablet": "Tablet",
    "phone": "Phone",
    "ereader": "E-reader",
    "camera": "Camera",
    "power_bank": "Power bank",
    "charger": "Charger / adapter"
}


VARIANT_NAMES = {

    "small": "Small / lightweight",
    "large": "Large",

    "standard": "Standard",

    "compact": "Compact",
    "mirrorless": "Mirrorless",

    "medium": "Medium",

    "laptop": "Laptop charger"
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
# CHOOSE DEVICE TYPE
# ===================================

def choose_device_type():

    device_types = list(
        ELECTRONICS_WEIGHTS.keys()
    )

    print()
    print("=" * 50)
    print("              Electronics Type")
    print("=" * 50)

    for index, device_type in enumerate(
        device_types,
        start=1
    ):

        print(
            f"{index}. "
            f"{DEVICE_NAMES[device_type]}"
        )


    while True:

        try:

            choice = int(
                input(
                    "Choose device type: "
                )
            )

            if (
                choice < 1
                or
                choice > len(device_types)
            ):

                print(
                    "Invalid option."
                )

                continue


            return device_types[
                choice - 1
            ]


        except ValueError:

            print(
                "Please enter a number."
            )


# ===================================
# CHOOSE VARIANT
# ===================================

def choose_variant(
    device_type
):

    variants = list(
        ELECTRONICS_WEIGHTS[
            device_type
        ].keys()
    )


    if len(variants) == 1:

        return variants[0]


    print()
    print("=" * 50)
    print("              Device Variant")
    print("=" * 50)


    for index, variant in enumerate(
        variants,
        start=1
    ):

        print(
            f"{index}. "
            f"{VARIANT_NAMES[variant]}"
        )


    while True:

        try:

            choice = int(
                input(
                    "Choose variant: "
                )
            )

            if (
                choice < 1
                or
                choice > len(variants)
            ):

                print(
                    "Invalid option."
                )

                continue


            return variants[
                choice - 1
            ]


        except ValueError:

            print(
                "Please enter a number."
            )


# ===================================
# PREDICTION FUNCTION
# ===================================

def predict_electronics_weight(
    device_type,
    variant,
    quantity=1
):

    single_weight = (
        ELECTRONICS_WEIGHTS[
            device_type
        ][
            variant
        ]
    )

    total_weight = (
        single_weight
        * quantity
    )

    return (
        single_weight,
        total_weight
    )


# ===================================
# INTERACTIVE PREDICTOR
# ===================================

def get_electronics_weight():

    device_type = (
        choose_device_type()
    )

    variant = (
        choose_variant(
            device_type
        )
    )

    quantity = get_positive_integer(
        "Quantity: "
    )


    (
        single_weight,
        total_weight
    ) = predict_electronics_weight(
        device_type,
        variant,
        quantity
    )


    print()
    print("=" * 50)
    print("       Electronics Weight Prediction")
    print("=" * 50)

    print(
        f"Device: "
        f"{DEVICE_NAMES[device_type]}"
    )

    print(
        f"Variant: "
        f"{VARIANT_NAMES[variant]}"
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
        "Reference-based estimate."
    )

    print(
        "Actual device weight depends "
        "on model and configuration."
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

    get_electronics_weight()