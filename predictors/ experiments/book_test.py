# -----------------------------------
# Book Predictor Test Set
# -----------------------------------

PAPER_GSM = 52
COVER_GSM = 225


TEST_BOOKS = [
    {
        "title": "Love At First Book",
        "pages": 352,
        "width": 0.130,
        "height": 0.198,
        "actual_weight": 0.247
    },
    {
        "title": "Are You Happy Now",
        "pages": 368,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.255
    },
    {
        "title": "The Door",
        "pages": 272,
        "width": 0.128,
        "height": 0.198,
        "actual_weight": 0.186
    },
    {
        "title": "The Guest",
        "pages": 304,
        "width": 0.130,
        "height": 0.198,
        "actual_weight": 0.217
    },
    {
        "title": "Happy Place",
        "pages": 400,
        "width": 0.128,
        "height": 0.197,
        "actual_weight": 0.269
    },
    {
        "title": "Beautiful Nightmares",
        "pages": 736,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.501
    }
]


def predict_weight(book):
    area = book["width"] * book["height"]

    sheets = book["pages"] / 2

    paper_weight_grams = (
        sheets
        * area
        * PAPER_GSM
    )

    cover_area = 2 * area

    cover_weight_grams = (
        cover_area
        * COVER_GSM
    )

    total_weight_kg = (
        paper_weight_grams
        + cover_weight_grams
    ) / 1000

    return total_weight_kg


def absolute_error(predicted, actual):
    return abs(predicted - actual)


def percentage_error(predicted, actual):
    return (
        abs(predicted - actual)
        / actual
    ) * 100


print("=" * 65)
print("             Book Predictor Test Set")
print("=" * 65)

print(f"Fixed paper GSM: {PAPER_GSM}")
print(f"Fixed cover GSM: {COVER_GSM}")

total_absolute_error = 0
total_percentage_error = 0


for book in TEST_BOOKS:

    predicted = predict_weight(book)

    actual = book["actual_weight"]

    abs_error = absolute_error(
        predicted,
        actual
    )

    percent_error = percentage_error(
        predicted,
        actual
    )

    total_absolute_error += abs_error
    total_percentage_error += percent_error

    print()
    print(book["title"])
    print("-" * 65)

    print(
        f"Pages: "
        f"{book['pages']}"
    )

    print(
        f"Dimensions: "
        f"{book['width'] * 1000:.0f} x "
        f"{book['height'] * 1000:.0f} mm"
    )

    print(
        f"Actual weight: "
        f"{actual:.3f} kg"
    )

    print(
        f"Predicted weight: "
        f"{predicted:.3f} kg"
    )

    print(
        f"Absolute error: "
        f"{abs_error:.3f} kg"
    )

    print(
        f"Percentage error: "
        f"{percent_error:.1f}%"
    )


number_of_books = len(TEST_BOOKS)

mean_absolute_error = (
    total_absolute_error
    / number_of_books
)

mean_percentage_error = (
    total_percentage_error
    / number_of_books
)


print()
print("=" * 65)
print("Test Summary")
print("=" * 65)

print(
    f"Number of unseen books tested: "
    f"{number_of_books}"
)

print(
    f"Mean Absolute Error: "
    f"{mean_absolute_error:.3f} kg"
)

print(
    f"Mean Percentage Error: "
    f"{mean_percentage_error:.1f}%"
)

print("=" * 65)