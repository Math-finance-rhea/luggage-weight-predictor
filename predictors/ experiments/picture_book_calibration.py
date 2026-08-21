# -----------------------------------
# Picture Book Weight Model
# Calibration + Unseen Test
# -----------------------------------


# ===================================
# 1. CALIBRATION DATA
# ===================================

CALIBRATION_BOOKS = [
    {
        "title": "Pow!",
        "pages": 32,
        "width": 0.251,
        "height": 0.250,
        "thickness": 0.004,
        "actual_weight": 0.200
    },

    {
        "title": "Patrick",
        "pages": 32,
        "width": 0.230,
        "height": 0.285,
        "thickness": 0.004,
        "actual_weight": 0.207
    },

    {
        "title": "More Would You Rather",
        "pages": 32,
        "width": 0.255,
        "height": 0.295,
        "thickness": 0.004,
        "actual_weight": 0.240
    },

    {
        "title": "Mountain and Cloud",
        "pages": 32,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.003,
        "actual_weight": 0.178
    },

    {
        "title": "Mummy and Me",
        "pages": 32,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.004,
        "actual_weight": 0.184
    },

    {
        "title": "Listen",
        "pages": 40,
        "width": 0.220,
        "height": 0.260,
        "thickness": 0.004,
        "actual_weight": 0.220
    },

    {
        "title": "The Puddleman",
        "pages": 32,
        "width": 0.226,
        "height": 0.298,
        "thickness": 0.003,
        "actual_weight": 0.177
    },

    {
        "title": "Maya & Marley and the Great Big Tidy Up",
        "pages": 32,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.003,
        "actual_weight": 0.186
    },

    {
        "title": "Jim and the Beanstalk",
        "pages": 40,
        "width": 0.230,
        "height": 0.260,
        "thickness": 0.004,
        "actual_weight": 0.191
    },

    {
        "title": "Motor Miles",
        "pages": 32,
        "width": 0.215,
        "height": 0.280,
        "thickness": 0.003,
        "actual_weight": 0.193
    }
]


# ===================================
# 2. UNSEEN TEST DATA
# ===================================

# IMPORTANT:
# These books are NOT used to choose a, b or c.
# They are only used after calibration.

TEST_BOOKS = [
    {
        "title": "Peppa Goes to London",
        "pages": 32,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.005,
        "actual_weight": 0.196
    },

    {
        "title": "Llama Destroys the World",
        "pages": 40,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.004,
        "actual_weight": 0.239
    },

    {
        "title": "Dr Dog",
        "pages": 40,
        "width": 0.250,
        "height": 0.249,
        "thickness": 0.004,
        "actual_weight": 0.188
    },

    {
        "title": "Ms Rachel: Happy Birthday, Wonderful You!",
        "pages": 40,
        "width": 0.250,
        "height": 0.250,
        "thickness": 0.004,
        "actual_weight": 0.220
    },

    {
        "title": "Hot Wheels: The Race Before Christmas",
        "pages": 40,
        "width": 0.250,
        "height": 0.249,
        "thickness": 0.003,
        "actual_weight": 0.219
    },

    {
        "title": "John Patrick Norman McHennessy",
        "pages": 40,
        "width": 0.250,
        "height": 0.246,
        "thickness": 0.004,
        "actual_weight": 0.236
    }
]


# ===================================
# 3. FEATURE FUNCTIONS
# ===================================

def make_features(book):

    page_area_feature = (
        book["pages"]
        * book["width"]
        * book["height"]
    )

    volume_feature = (
        book["width"]
        * book["height"]
        * book["thickness"]
    )

    return (
        page_area_feature,
        volume_feature
    )


def predict_weight(book, a, b, c):

    page_area_feature, volume_feature = (
        make_features(book)
    )

    predicted = (
        a * page_area_feature
        + b * volume_feature
        + c
    )

    return predicted


# ===================================
# 4. ERROR FUNCTIONS
# ===================================

def absolute_error(predicted, actual):

    return abs(
        predicted - actual
    )


def percentage_error(predicted, actual):

    return (
        absolute_error(
            predicted,
            actual
        )
        / actual
    ) * 100


def calculate_mae(
    books,
    a,
    b,
    c
):

    total_error = 0

    for book in books:

        predicted = predict_weight(
            book,
            a,
            b,
            c
        )

        actual = book["actual_weight"]

        total_error += absolute_error(
            predicted,
            actual
        )

    return (
        total_error
        / len(books)
    )


# ===================================
# 5. CALIBRATION
# ===================================

best_mae = float("inf")

best_a = None
best_b = None
best_c = None


for a_step in range(0, 101):

    a = a_step / 1000

    for b_step in range(0, 101):

        b = b_step * 10

        for c_step in range(0, 51):

            c = c_step / 1000

            mae = calculate_mae(
                CALIBRATION_BOOKS,
                a,
                b,
                c
            )

            if mae < best_mae:

                best_mae = mae

                best_a = a
                best_b = b
                best_c = c


# ===================================
# 6. CALIBRATION RESULTS
# ===================================

print("=" * 70)
print("          Picture Book Calibration")
print("=" * 70)

print(
    f"Number of calibration books: "
    f"{len(CALIBRATION_BOOKS)}"
)

print(
    f"Best a: "
    f"{best_a}"
)

print(
    f"Best b: "
    f"{best_b}"
)

print(
    f"Best c: "
    f"{best_c}"
)

print(
    f"Calibration MAE: "
    f"{best_mae:.3f} kg"
)

print("=" * 70)


# ===================================
# 7. UNSEEN TEST
# ===================================

print()
print()
print("=" * 70)
print("            Unseen Picture Book Test")
print("=" * 70)

print(
    "The calibrated parameters are now frozen."
)

print(
    "The test books were NOT used during calibration."
)

print("-" * 70)


test_absolute_error_total = 0
test_percentage_error_total = 0

worst_book = None
largest_percentage_error = 0


for book in TEST_BOOKS:

    predicted = predict_weight(
        book,
        best_a,
        best_b,
        best_c
    )

    actual = book["actual_weight"]

    abs_error = absolute_error(
        predicted,
        actual
    )

    percent_error = percentage_error(
        predicted,
        actual
    )

    test_absolute_error_total += abs_error
    test_percentage_error_total += percent_error


    if percent_error > largest_percentage_error:

        largest_percentage_error = (
            percent_error
        )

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
        f"Thickness: "
        f"{book['thickness'] * 1000:.1f} mm"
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


# ===================================
# 8. TEST SUMMARY
# ===================================

number_of_test_books = len(
    TEST_BOOKS
)

test_mae = (
    test_absolute_error_total
    / number_of_test_books
)

test_mpe = (
    test_percentage_error_total
    / number_of_test_books
)


print()
print("=" * 70)
print("Unseen Test Summary")
print("=" * 70)

print(
    f"Number of unseen books tested: "
    f"{number_of_test_books}"
)

print(
    f"Frozen a: "
    f"{best_a}"
)

print(
    f"Frozen b: "
    f"{best_b}"
)

print(
    f"Frozen c: "
    f"{best_c}"
)

print(
    f"Test Mean Absolute Error: "
    f"{test_mae:.3f} kg"
)

print(
    f"Test Mean Percentage Error: "
    f"{test_mpe:.1f}%"
)

print(
    f"Worst-performing test book: "
    f"{worst_book}"
)

print(
    f"Largest percentage error: "
    f"{largest_percentage_error:.1f}%"
)

print("=" * 70)


# ===================================
# 9. GENERALISATION ASSESSMENT
# ===================================

print()
print("Generalisation Assessment")
print("-" * 70)

if test_mpe < 5:

    print(
        "Excellent performance on unseen "
        "picture books."
    )

elif test_mpe < 10:

    print(
        "Good performance on unseen "
        "picture books."
    )

elif test_mpe < 20:

    print(
        "Moderate performance. "
        "Additional features may improve "
        "the model."
    )

else:

    print(
        "Weak generalisation. "
        "The current picture-book model "
        "needs additional features."
    )

print("-" * 70)