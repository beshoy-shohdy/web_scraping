# 🏆 YallaKora Match Scraper

A Python script that scrapes football match data from **YallaKora** for
a specific date and exports the results to a **CSV file**.

------------------------------------------------------------------------

## 📌 Features

-   User input for match date\
-   Scrapes:
    -   Tournament name\
    -   Team A\
    -   Team B\
    -   Match result\
    -   Match time\
-   Saves data in a CSV file with Arabic UTF-8 encoding

------------------------------------------------------------------------

## 🛠 Requirements

Make sure you have Python 3.8+ installed, then install the required
libraries:

``` bash
pip install requests beautifulsoup4 lxml
```

------------------------------------------------------------------------

## ▶️ How to Run

1.  Run the script:

``` bash
python main.py
```

2.  Enter the match date in the following format:

``` text
mm/dd/yyyy
```

Example:

``` text
01/27/2026
```

3.  After execution, a file named:

``` text
match_info.csv
```

will be created at:

``` text
desktop
```

> You can change the output path directly in the code if needed.

------------------------------------------------------------------------

## 📄 CSV Output Example

  Tournament        Team A    Team B    Result   Time
  ----------------- --------- --------- -------- -------
  Egyptian League   Al Ahly   Zamalek   2 -- 1   09:00

------------------------------------------------------------------------

## ⚠️ Notes

-   This script depends on the current HTML structure of YallaKora.
-   If the website layout changes, the scraper may need updates.
-   If no matches exist on the selected date, the CSV file may be empty.