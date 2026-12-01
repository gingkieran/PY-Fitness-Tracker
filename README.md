## Created by GingKieran.

A small Python tool that reads a coaching progress-tracker CSV and graphs
body weight, daily steps, performance or any other metric over time.

## How to use:
- Place your CSV in the project folder and make sure the filename in
`main.py`. 
- Run main.py an enter the file name
- Follow the questions and confirm the data is correct

You'll be prompted for:

1. The **body weight** column name (e.g. `bw`)
2. The **data1** column name (e.g. `steps`)
3. The **data2** column name (e.g. `energy`)
4. Confirmation that the extracted data looks right (`y` / `n`). Answering `n` restarts the prompt.
5. The unit label for the weight graph (e.g. `lbs`)

## Expected CSV format

- Each metric lives in its own column, with a header cell containing the name you search for.
- Numbers may contain thousands separators (`10,289`)
- Rows containing the word strings are ignored, numbers only.
- 
## Known limitations

- Only the first matching column is used, try to use the full name of the column.
- Rows from the sheet's  with `EXAMPLE` block are included unless removed from the CSV (all data on that column will be included).

![alt text](https://github.com/gingkieran/fitnesstracker/blob/main/screenshots/Screenshot%202026-12-01%20at%2014.16.48.png "screenshot1")
![alt text](https://github.com/gingkieran/fitnesstracker/blob/main/screenshots/Screenshot%202026-12-01%20at%2014.17.19.png "screenshot2")
