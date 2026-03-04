# FruityVice Fruit Lookup

This project is a small Python program that interacts with the **FruityVice API** to fetch information about fruits and display it in different formats.

The program allows the user to enter the name of a fruit and retrieves information such as:

* Name
* ID
* Family
* Sugar (grams)
* Carbohydrates (grams)

The data can be displayed in either **human-readable** format or **machine-readable JSON** format.

---

## Requirements

* Python 3
* `requests` library

Install dependencies using:

```
pip install -r requirements.txt
```

---

## How to Run

Run the program from the command line:

```
python test.py
```

You will then be prompted to enter:

1. A fruit name (for example: `apple`, `banana`, `strawberry`)
2. The output format (`human` or `json`)

Example:

```
Enter fruit name: banana
Choose output format (human/json): human
```

Output:

```
Name: Banana
ID: 1
Family: Musaceae
Sugar: 12.2 g
Carbohydrates: 22.0 g
```

JSON output example:

```
{
  "name": "Banana",
  "id": 1,
  "family": "Musaceae",
  "sugar": 12.2,
  "carbohydrates": 22.0
}
```

---

## Error Handling

The program handles common errors:

* If the fruit name is not recognised (e.g. `wineberry` or `bannanna`)
* If the FruityVice API is unavailable
* If an invalid output format is selected

---

## Project Structure

```
project/
│
├── fruit.py        # Library functions for API interaction and formatting
├── test.py         # Command-line interface for running the program
├── requirements.txt
└── README.md
```

---

## API

This project uses the **FruityVice REST API**:

https://www.fruityvice.com/api/fruit/all

Example endpoint:

```
https://www.fruityvice.com/api/fruit/banana
```

---

