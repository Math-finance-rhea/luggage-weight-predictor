# -----------------------------------
# Book Weight Predictor Validation
# -----------------------------------
# Real-world validation examples

#
# Each book contains:
# - title
# - number of pages
# - approximate book dimensions
# - paper type assumption
# - cover type
# - actual published weight
#
# IMPORTANT:
# "paper_type" is not directly provided by publishers.
# For this first validation experiment, we assume "normal".
#
# These examples are used to test how well the current
# physical estimation model performs.


BOOK_DATA = [
    {
        "title": "Wishful Thinking",
        "pages": 496,
        "width": 0.110,
        "height": 0.178,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.260
    },

    {
        "title": "Perfect Party Games",
        "pages": 224,
        "width": 0.129,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.160
    },

    {
        "title": "Two for the Dough",
        "pages": 336,
        "width": 0.110,
        "height": 0.180,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.182
    },

    {
        "title": "The Trap",
        "pages": 384,
        "width": 0.106,
        "height": 0.178,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.198
    },

    {
        "title": "Sweet as Sin",
        "pages": 256,
        "width": 0.108,
        "height": 0.178,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.137
    },

    {
        "title": "A Safe Place",
        "pages": 320,
        "width": 0.129,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.224
    },

    {
        "title": "Parasites Like Us",
        "pages": 400,
        "width": 0.127,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.273
    },

    {
        "title": "The Mill Girls",
        "pages": 320,
        "width": 0.126,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.218
    },

    {
        "title": "A Place Called Home",
        "pages": 400,
        "width": 0.129,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.277
    },

    {
        "title": "North Star",
        "pages": 320,
        "width": 0.130,
        "height": 0.198,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.232
    },

    {
        "title": "Haaland",
        "pages": 320,
        "width": 0.128,
        "height": 0.197,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.222
    },

    {
        "title": "The Buddha's Book Of Daily Meditations",
        "pages": 400,
        "width": 0.127,
        "height": 0.196,
        "paper_type": "normal",
        "cover_type": "paperback",
        "actual_weight": 0.270
    }
]


PAPER_GSM_RANGES = {
    "thin": (60, 70),
    "normal": (70, 90),
    "thick": (90, 120)
}


PAPERBACK_COVER_GSM_RANGE = (200, 250)


def estimate_custom_book_weight(
    pages,
    width,
    height,
    paper_type,
    cover_type
):
    """
    Estimate book weight using exact book dimensions.

    Unlike the main predictor, this validation function
    does not restrict books to A4, A5 or B5 sizes.
    """

    if paper_type not in PAPER_GSM_RANGES:
        return None

    area = width * height

    low_gsm, high_gsm = PAPER_GSM_RANGES[paper_type]

    # Two printed pages normally correspond
    # to one physical sheet.
    sheets = pages / 2

    low_paper_grams = (
        sheets
        * area
        * low_gsm
    )

    high_paper_grams = (
        sheets
        * area
        * high_gsm
    )

    low_paper_kg = low_paper_grams / 1000
    high_paper_kg = high_paper_grams / 1000


    if cover_type == "paperback":

        low_cover_gsm, high_cover_gsm = (
            PAPERBACK_COVER_GSM_RANGE
        )

        # Front + back cover
        cover_area = 2 * area

        low_cover_kg = (
            cover_area
            * low_cover_gsm
        ) / 1000

        high_cover_kg = (
            cover_area
            * high_cover_gsm
        ) / 1000

    else:
        low_cover_kg = 0
        high_cover_kg = 0


    low_total = (
        low_paper_kg
        + low_cover_kg
    )

    high_total = (
        high_paper_kg
        + high_cover_kg
    )

    estimated_weight = (
        low_total
        + high_total
    ) / 2

    return estimated_weight


def absolute_error(predicted, actual):
    return abs(predicted - actual)


def percentage_error(predicted, actual):
    return (
        abs(predicted - actual)
        / actual
    ) * 100


print("=" * 70)
print("              Book Predictor Validation")
print("=" * 70)


total_absolute_error = 0
total_percentage_error = 0

number_of_books = len(BOOK_DATA)


for book in BOOK_DATA:

    predicted_weight = estimate_custom_book_weight(
        book["pages"],
        book["width"],
        book["height"],
        book["paper_type"],
        book["cover_type"]
    )

    actual_weight = book["actual_weight"]

    abs_error = absolute_error(
        predicted_weight,
        actual_weight
    )

    percent_error = percentage_error(
        predicted_weight,
        actual_weight
    )

    total_absolute_error += abs_error
    total_percentage_error += percent_error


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
        f"{actual_weight:.3f} kg"
    )

    print(
        f"Predicted weight: "
        f"{predicted_weight:.3f} kg"
    )

    print(
        f"Absolute error: "
        f"{abs_error:.3f} kg"
    )

    print(
        f"Percentage error: "
        f"{percent_error:.1f}%"
    )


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
print("Validation Summary")
print("=" * 70)

print(
    f"Number of books tested: "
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

print("=" * 70)