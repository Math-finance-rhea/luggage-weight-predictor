# -----------------------------------
# Book Predictor Stress Test
# -----------------------------------

# Parameters are frozen.
# They were obtained from the calibration dataset
# and MUST NOT be changed using the stress-test results.

PAPER_GSM = 52
COVER_GSM = 225


STRESS_TEST_BOOKS = [
    {
        "title": "Elephant",
        "pages": 128,
        "width": 0.128,
        "height": 0.197,
        "actual_weight": 0.098
    },

    {
        "title": "Whatever is Rational is Tolerable",
        "pages": 128,
        "width": 0.112,
        "height": 0.180,
        "actual_weight": 0.072
    },

    {
        "title": "Cloudmoney",
        "pages": 304,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.213
    },

    {
        "title": "Bittersweet",
        "pages": 512,
        "width": 0.106,
        "height": 0.177,
        "actual_weight": 0.262
    },

    {
        "title": "Answered Prayers",
        "pages": 416,
        "width": 0.107,
        "height": 0.177,
        "actual_weight": 0.216
    },

    {
        "title": "Quicksands",
        "pages": 384,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.500
    },

    {
        "title": "One Last Look",
        "pages": 304,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.500
    },

    {
        "title": "Pow!",
        "pages": 32,
        "width": 0.251,
        "height": 0.250,
        "actual_weight": 0.200
    }
]


def predict_weight(book):
    """
    Predict paperback book weight using the
    previously calibrated physical model.
    """

    page_area = (
        book["width"]
        * book["height"]
    )

    # Two printed pages correspond approximately
    # to one physical sheet.
    sheets = book["pages"] / 2

    paper_weight_grams = (
        sheets
        * page_area
        * PAPER_GSM
    )

    # Approximate front + back paperback covers.
    cover_area = 2 * page_area

    cover_weight_grams = (
        cover_area
        * COVER_GSM
    )

    total_weight_grams = (
        paper_weight_grams
        + cover_weight_grams
    )

    return total_weight_grams / 1000


def absolute_error(predicted, actual):
    return abs(predicted - actual)


def percentage_error(predicted, actual):
    return (
        absolute_error(predicted, actual)
        / actual
    ) * 100


print("=" * 70)
print("               Book Predictor Stress Test")
print("=" * 70)

print(f"Frozen paper GSM: {PAPER_GSM}")
print(f"Frozen cover GSM: {COVER_GSM}")

print()
print(
    "These parameters will NOT be recalibrated "
    "using the stress-test data."
)

print("=" * 70)


total_absolute_error = 0
total_percentage_error = 0

largest_error = 0
worst_book = None


for book in STRESS_TEST_BOOKS:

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


    if percent_error > largest_error:
        largest_error = percent_error
        worst_book = book["title"]


    print()
    print(book["title"])
    print("-" * 70)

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


number_of_books = len(STRESS_TEST_BOOKS)

mean_absolute_error = (
    total_absolute_error
    / number_of_books
)

mean_percentage_error = (
    total_percentage_error
    / number_of_books
)


print()
print("=" * 70)
print("Stress Test Summary")
print("=" * 70)

print(
    f"Number of stress-test books: "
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

print(
    f"Worst-performing book: "
    f"{worst_book}"
)

print(
    f"Largest percentage error: "
    f"{largest_error:.1f}%"
)

print("=" * 70)


# -----------------------------------
# Simple model assessment
# -----------------------------------

print()
print("Model Assessment")
print("-" * 70)

if mean_percentage_error < 5:
    print(
        "Excellent generalisation across "
        "the stress-test dataset."
    )

elif mean_percentage_error < 10:
    print(
        "Good generalisation, but some "
        "additional features may improve accuracy."
    )

elif mean_percentage_error < 20:
    print(
        "Moderate performance. The simple "
        "GSM model is missing important features."
    )

else:
    print(
        "Poor performance on diverse books. "
        "Additional book characteristics are needed."
    )

print("-" * 70)