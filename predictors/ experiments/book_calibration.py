# -----------------------------------
# Book Weight Predictor Calibration
# -----------------------------------

BOOK_DATA = [
    {
        "title": "Wishful Thinking",
        "pages": 496,
        "width": 0.110,
        "height": 0.178,
        "actual_weight": 0.260
    },
    {
        "title": "Perfect Party Games",
        "pages": 224,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.160
    },
    {
        "title": "Two for the Dough",
        "pages": 336,
        "width": 0.110,
        "height": 0.180,
        "actual_weight": 0.182
    },
    {
        "title": "The Trap",
        "pages": 384,
        "width": 0.106,
        "height": 0.178,
        "actual_weight": 0.198
    },
    {
        "title": "Sweet as Sin",
        "pages": 256,
        "width": 0.108,
        "height": 0.178,
        "actual_weight": 0.137
    },
    {
        "title": "A Safe Place",
        "pages": 320,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.224
    },
    {
        "title": "Parasites Like Us",
        "pages": 400,
        "width": 0.127,
        "height": 0.198,
        "actual_weight": 0.273
    },
    {
        "title": "The Mill Girls",
        "pages": 320,
        "width": 0.126,
        "height": 0.198,
        "actual_weight": 0.218
    },
    {
        "title": "A Place Called Home",
        "pages": 400,
        "width": 0.129,
        "height": 0.198,
        "actual_weight": 0.277
    },
    {
        "title": "North Star",
        "pages": 320,
        "width": 0.130,
        "height": 0.198,
        "actual_weight": 0.232
    },
    {
        "title": "Haaland",
        "pages": 320,
        "width": 0.128,
        "height": 0.197,
        "actual_weight": 0.222
    },
    {
        "title": "The Buddha's Book Of Daily Meditations",
        "pages": 400,
        "width": 0.127,
        "height": 0.196,
        "actual_weight": 0.270
    }
]


def predict_weight(book, paper_gsm, cover_gsm):
    area = book["width"] * book["height"]

    sheets = book["pages"] / 2

    paper_weight_grams = (
        sheets
        * area
        * paper_gsm
    )

    cover_area = 2 * area

    cover_weight_grams = (
        cover_area
        * cover_gsm
    )

    total_weight_kg = (
        paper_weight_grams
        + cover_weight_grams
    ) / 1000

    return total_weight_kg


def calculate_mae(paper_gsm, cover_gsm):
    total_error = 0

    for book in BOOK_DATA:
        predicted = predict_weight(
            book,
            paper_gsm,
            cover_gsm
        )

        actual = book["actual_weight"]

        error = abs(predicted - actual)

        total_error += error

    mae = total_error / len(BOOK_DATA)

    return mae


best_mae = float("inf")
best_paper_gsm = None
best_cover_gsm = None


# Try paper GSM values from 30 to 100
for paper_gsm in range(30, 101):

    # Try cover GSM values from 100 to 300
    for cover_gsm in range(100, 301):

        mae = calculate_mae(
            paper_gsm,
            cover_gsm
        )

        if mae < best_mae:
            best_mae = mae
            best_paper_gsm = paper_gsm
            best_cover_gsm = cover_gsm


print("=" * 60)
print("        Book Predictor Calibration")
print("=" * 60)

print(
    f"Best paper GSM: "
    f"{best_paper_gsm}"
)

print(
    f"Best cover GSM: "
    f"{best_cover_gsm}"
)

print(
    f"Lowest Mean Absolute Error: "
    f"{best_mae:.3f} kg"
)

print("=" * 60)


print()
print("Predictions using calibrated parameters:")
print("-" * 60)


total_percentage_error = 0


for book in BOOK_DATA:

    predicted = predict_weight(
        book,
        best_paper_gsm,
        best_cover_gsm
    )

    actual = book["actual_weight"]

    absolute_error = abs(
        predicted - actual
    )

    percentage_error = (
        absolute_error / actual
    ) * 100

    total_percentage_error += percentage_error

    print()
    print(book["title"])

    print(
        f"Actual: "
        f"{actual:.3f} kg"
    )

    print(
        f"Predicted: "
        f"{predicted:.3f} kg"
    )

    print(
        f"Absolute error: "
        f"{absolute_error:.3f} kg"
    )

    print(
        f"Percentage error: "
        f"{percentage_error:.1f}%"
    )


mean_percentage_error = (
    total_percentage_error
    / len(BOOK_DATA)
)


print()
print("=" * 60)
print("Calibration Summary")
print("=" * 60)

print(
    f"Best paper GSM: "
    f"{best_paper_gsm}"
)

print(
    f"Best cover GSM: "
    f"{best_cover_gsm}"
)

print(
    f"Mean Absolute Error: "
    f"{best_mae:.3f} kg"
)

print(
    f"Mean Percentage Error: "
    f"{mean_percentage_error:.1f}%"
)

print("=" * 60)