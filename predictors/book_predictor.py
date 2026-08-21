# -----------------------------------
# Feature-Based Book Weight Predictor
# -----------------------------------


STANDARD_PAPER_GSM = 52
STANDARD_COVER_GSM = 225

PICTURE_A = 0.042
PICTURE_B = 320
PICTURE_C = 0.035


BOOK_SIZES = {
    "a4": (0.210, 0.297),
    "a5": (0.148, 0.210),
    "b5": (0.176, 0.250)
}


def get_positive_number(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Value must be greater than 0.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_book_dimensions():
    print()
    print("Book size:")
    print("1. A4")
    print("2. A5")
    print("3. B5")
    print("4. Enter custom dimensions")

    choice = input("Choose an option: ")

    if choice == "1":
        return BOOK_SIZES["a4"]

    elif choice == "2":
        return BOOK_SIZES["a5"]

    elif choice == "3":
        return BOOK_SIZES["b5"]

    elif choice == "4":
        width_mm = get_positive_number(
            "Book width (mm): "
        )

        height_mm = get_positive_number(
            "Book height (mm): "
        )

        return (
            width_mm / 1000,
            height_mm / 1000
        )

    else:
        return None


def predict_standard_book(
    pages,
    width,
    height
):
    area = width * height

    sheets = pages / 2

    paper_weight_grams = (
        sheets
        * area
        * STANDARD_PAPER_GSM
    )

    cover_area = 2 * area

    cover_weight_grams = (
        cover_area
        * STANDARD_COVER_GSM
    )

    total_weight_kg = (
        paper_weight_grams
        + cover_weight_grams
    ) / 1000

    return total_weight_kg


def predict_picture_book(
    pages,
    width,
    height,
    thickness_mm
):
    thickness_m = thickness_mm / 1000

    page_area_feature = (
        pages
        * width
        * height
    )

    volume_feature = (
        width
        * height
        * thickness_m
    )

    predicted_weight = (
        PICTURE_A
        * page_area_feature
        + PICTURE_B
        * volume_feature
        + PICTURE_C
    )

    return predicted_weight


if __name__ == "__main__":

    print("=" * 55)
    print("            Book Weight Predictor")
    print("=" * 55)

    print()
    print("Book type:")
    print("1. Standard paperback / novel")
    print("2. Picture book")
    print("3. Textbook")
    print("4. Art / photography book")

    book_type = input(
        "Choose book type: "
    )

    pages = int(
        get_positive_number(
            "Number of pages: "
        )
    )

    dimensions = get_book_dimensions()

    if dimensions is None:
        print("Invalid book size.")

    else:
        width, height = dimensions

        if book_type == "1":

            predicted_weight = predict_standard_book(
                pages,
                width,
                height
            )

            print()
            print("=" * 55)
            print("Standard Paperback Prediction")
            print("=" * 55)

            print(f"Pages: {pages}")

            print(
                f"Dimensions: "
                f"{width * 1000:.0f} x "
                f"{height * 1000:.0f} mm"
            )

            print("-" * 55)

            print(
                f"Estimated weight: "
                f"{predicted_weight:.3f} kg"
            )

            print("=" * 55)


        elif book_type == "2":

            thickness_mm = get_positive_number(
                "Book thickness (mm): "
            )

            predicted_weight = predict_picture_book(
                pages,
                width,
                height,
                thickness_mm
            )

            print()
            print("=" * 55)
            print("Picture Book Prediction")
            print("=" * 55)

            print(f"Pages: {pages}")

            print(
                f"Dimensions: "
                f"{width * 1000:.0f} x "
                f"{height * 1000:.0f} mm"
            )

            print(
                f"Thickness: "
                f"{thickness_mm:.1f} mm"
            )

            print("-" * 55)

            print(
                f"Estimated weight: "
                f"{predicted_weight:.3f} kg"
            )

            print()
            print(
                "Unseen-test mean percentage "
                "error was approximately 8.9%."
            )

            print("=" * 55)


        elif book_type == "3":

            print(
                "Textbook prediction "
                "is not calibrated yet."
            )


        elif book_type == "4":

            print(
                "Art / photography book prediction "
                "is not calibrated yet."
            )


        else:

            print("Invalid book type.")