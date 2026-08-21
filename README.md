# Luggage Weight Predictor

Author: Xirui Gong

---

## Project Overview

Packing for a flight often raises one important question:

**Will my suitcase exceed the airline weight limit?**

This project builds a modular luggage weight prediction tool using Python.

Instead of requiring the user to know the exact weight of every item in advance, the program estimates the weight of supported item categories using observable features, calibrated models, and real-product reference data.

The project combines practical travel planning with mathematical modelling, feature engineering, model validation, and Python programming.

---

## Features

The current version allows users to:

- choose a baggage weight allowance
- use common baggage limits or enter a custom limit
- add multiple luggage items
- predict the weight of supported item categories
- manually enter weights for unsupported items
- automatically avoid duplicate item names
- modify item weights
- remove packed items
- display all packed items
- calculate total luggage weight
- calculate remaining baggage allowance
- calculate percentage of baggage allowance used
- detect overweight luggage
- change the baggage limit without restarting the program

---

## Supported Predictors

The project currently contains four main prediction modules:

- Book Predictor
- Clothing Predictor
- Shoes Predictor
- Electronics Predictor

Items that are not covered by these predictors can still be added manually.

---

## Book Predictor

The Book Predictor is the most extensively developed and tested model in the project.

It currently supports:

- Standard paperback / novel
- Picture book

### Standard Paperback Model

The standard paperback model uses a physical paper-weight approach.

The prediction is based on:

- number of pages
- book width
- book height
- paper GSM
- cover GSM

The basic model is:

Estimated book weight = paper weight + cover weight

Paper weight is estimated using:

number of sheets × page area × paper GSM

The current calibrated parameters are:

Paper GSM = 52

Cover GSM = 225

The standard paperback model was developed using real-world book specification data and tested on additional examples.

For example, a standard paperback with:

- 400 pages
- dimensions of approximately 129 mm × 198 mm

produces a predicted weight of approximately:

0.277 kg

---

### Picture Book Model

Picture books required a separate model because their construction differs from standard paperback novels.

The picture-book predictor uses:

- number of pages
- book width
- book height
- book thickness

Two engineered features are used.

Page area feature:

pages × width × height

Volume feature:

width × height × thickness

The prediction equation is:

weight = a × page_area_feature + b × volume_feature + c

The calibrated parameters are:

a = 0.042

b = 320

c = 0.035

The model was evaluated on an unseen test set.

Test performance:

Test Mean Absolute Error: 0.019 kg

Test Mean Percentage Error: 8.9%

Largest percentage error in the unseen test: 16.6%

This means the picture-book model showed useful generalisation performance for luggage-planning purposes.

The calibration and testing scripts are preserved in the project so that the modelling process can be reviewed and reproduced.

---

## Clothing Predictor

The Clothing Predictor estimates clothing weight using reference-based garment weights.

Supported categories currently include:

- T-shirt
- Shorts
- Jeans
- Trousers
- Hoodie

The predictor uses:

- clothing type
- garment construction category
- quantity

Construction categories are:

- Light
- Medium
- Heavy

The model uses reference weights based on comparable real-world garment specifications.

Unlike the Book Predictor, the Clothing Predictor is currently a reference-based estimation model rather than a fully calibrated statistical model.

The goal is practical luggage planning rather than gram-level measurement.

---

## Shoes Predictor

The Shoes Predictor estimates footwear weight using:

- shoe type
- main material / construction
- number of pairs

Supported shoe categories include:

- Running shoes
- Casual sneakers
- Formal shoes
- Sandals
- Hiking shoes
- Boots

Material and construction categories include:

- Mesh / textile
- Synthetic
- Leather / suede
- Mixed materials

The model uses reference pair weights based on comparable real-world footwear specifications.

For example, mesh running shoes are estimated at approximately:

0.590 kg per pair

Actual shoe weight may vary depending on:

- shoe size
- outsole construction
- cushioning
- upper materials
- waterproofing
- manufacturer

Therefore, the Shoes Predictor is intended for luggage planning rather than exact measurement.

---

## Electronics Predictor

The Electronics Predictor estimates the weight of common travel electronics.

Supported categories include:

- Laptop
- Tablet
- Phone
- E-reader
- Camera
- Power bank
- Charger / adapter

The model uses reference weights from common real-world devices and manufacturer specifications where available.

Different variants are supported depending on the device type.

Examples include:

- Small / lightweight
- Large
- Standard
- Compact
- Mirrorless

For example:

Small laptop reference weight:

1.230 kg

Small tablet reference weight:

0.464 kg

Actual electronics weight depends on the specific model and configuration, so predictions should be interpreted as planning estimates.

---

## Baggage Allowance

The program allows users to select a baggage allowance before packing.

Available preset limits are:

- 20 kg
- 23 kg
- 25 kg
- 30 kg
- 32 kg

Users can also enter a custom baggage limit.

The baggage allowance can also be changed while the program is running.

The program calculates:

- Current total weight
- Remaining allowance
- Allowance used percentage

If the suitcase exceeds the selected baggage limit, the program reports how many kilograms overweight it is.

---

## Example Output

    =======================================================
                    Current Luggage
    =======================================================

    book: 0.277 kg
    clothing: 0.600 kg
    shoes: 1.770 kg
    electronics: 1.230 kg
    toiletry: 1.200 kg

    -------------------------------------------------------

    Baggage limit: 23.000 kg
    Current total weight: 5.077 kg
    Remaining allowance: 17.923 kg
    Allowance used: 22.1%

    =======================================================

---

## Multiple Items

The program automatically prevents duplicate item names from overwriting previous entries.

For example, adding several books can produce:

    book
    book_2
    book_3

Adding several pairs or groups of shoes can produce:

    shoes
    shoes_2
    shoes_3

This allows several items from the same category to be stored independently.

---

## Skills Demonstrated

This project demonstrates practical use of:

- Python functions
- dictionaries
- loops
- conditional statements
- input validation
- exception handling
- reusable functions
- modular programming
- feature engineering
- physical modelling
- parameter calibration
- model validation
- unseen testing
- reference-based estimation
- error calculation
- program structure design
- debugging
- Git and GitHub workflow

---

## Model Development Process

The project gradually moved from simple manual weight entry toward more structured prediction models.

The general development process was:

real-world data  
→ feature selection  
→ model design  
→ calibration  
→ validation  
→ unseen testing  
→ integration into the luggage program

Different item categories use different modelling approaches because the available information and physical characteristics differ.

---

## Model Evaluation

### Book Predictor

The Book Predictor currently has the strongest validation process.

It includes:

- real-world specification data
- physical modelling
- parameter calibration
- validation
- stress testing
- unseen testing

The picture-book model achieved an unseen mean percentage error of approximately:

8.9%

---

### Clothing Predictor

The Clothing Predictor currently uses reference-based real-product weights.

It has not yet been calibrated using a large independent dataset.

---

### Shoes Predictor

The Shoes Predictor currently uses:

shoe type + material / construction + reference product weights

It is a reference-based estimation model rather than a trained statistical model.

---

### Electronics Predictor

The Electronics Predictor uses reference values from common real-world devices and manufacturer specifications where available.

Predictions should be interpreted as approximate values because electronics can vary substantially between models.

---

## Project Structure

    luggage-weight-predictor/
    │
    ├── luggage_predictor.py
    ├── README.md
    ├── requirements.txt
    │
    └── predictors/
        ├── book_predictor.py
        ├── clothing_predictor.py
        ├── shoes_predictor.py
        ├── electronics_predictor.py
        │
        └── experiments/
            ├── book_calibration.py
            ├── book_validation.py
            ├── book_test.py
            ├── book_stress_test.py
            └── picture_book_calibration.py

The main program is:

    luggage_predictor.py

The four prediction modules are stored in:

    predictors/

Calibration, testing, validation, and experimental scripts are stored in:

    predictors/experiments/

---

## How to Run

Open a terminal in the project directory.

Run:

    python3 luggage_predictor.py

The program will first ask the user to choose a baggage allowance.

The main menu is:

    1. Add item
    2. Change item weight
    3. Remove item
    4. Show luggage
    5. Change baggage limit
    6. Finish

---

## Running Individual Predictors

The predictors can also be tested independently.

Book Predictor:

    python3 predictors/book_predictor.py

Clothing Predictor:

    python3 predictors/clothing_predictor.py

Shoes Predictor:

    python3 predictors/shoes_predictor.py

Electronics Predictor:

    python3 predictors/electronics_predictor.py

---

## Requirements

The project currently uses standard Python functionality and does not require external Python packages.

Recommended version:

Python 3.9+

---

## Limitations

This project is designed for luggage planning rather than exact physical measurement.

Predicted weights may differ from actual weights because of factors such as:

- manufacturer
- product dimensions
- material
- construction
- size
- product model
- configuration
- accessories

The Book Predictor has undergone calibration and unseen testing.

The Clothing, Shoes, and Electronics Predictors currently rely mainly on reference-based estimation.

Therefore, their results should be treated as practical estimates rather than exact measurements.

---

## Future Improvements

Possible future improvements include:

- larger real-world datasets
- confidence intervals for predictions
- automated uncertainty estimates
- statistical cross-validation
- machine-learning regression models
- automatic saving and loading of luggage data
- CSV data storage
- airline-specific baggage rules
- graphical user interface
- web application
- additional luggage item categories
- automatic product specification lookup
- improved model comparison

---

## Why This Project Was Built

The project started from a simple practical question:

**Can luggage weight be estimated when a physical scale is not available?**

The first version was a basic luggage weight calculator.

During development, the project gradually moved away from assigning arbitrary average weights and toward using observable product characteristics and real-world reference data.

This led to several modelling approaches:

- physical modelling
- feature-based modelling
- parameter calibration
- model validation
- unseen testing
- reference-based estimation

The final program combines mathematical modelling with a practical Python application.

It also demonstrates how a simple everyday problem can gradually develop into a structured computational modelling project.

---

## Author

Xirui Gong