# Report Automation API

A small FastAPI project that turns a messy orders CSV into a clean summary
report. Upload a CSV file from the web page and get completed orders,
total amount, category-wise totals and the top category as clean cards.

Built by [Satyabhama Pani](https://github.com/Satyabhama-Pani) —
Python Backend & Business Automation Developer.

## What it does

- Accepts a CSV file upload through a REST API
- Cleans the data: removes extra spaces, skips cancelled orders and
  rows with missing or invalid amounts
- Returns a summary: completed orders, total amount, category totals
  and top category
- Shows the result on a simple Bootstrap page instead of raw JSON
- Gives clear error messages for wrong files

## Tech used

- Python and FastAPI for the backend API
- HTML, JavaScript (fetch + FormData) and basic Bootstrap for the page
- CORS middleware so the page can call the API

## API endpoints

- `GET /health` — checks that the API is running
- `POST /reports/upload` — upload a CSV file and get the summary

## CSV format

The CSV must have these columns:

```csv
order_id,customer,category,amount,status
1,Rahul,Electronics,15000,completed
2,Priya,Furniture,8000,completed
3,Amit,Electronics,5000,cancelled
```

Only rows with status `completed` and a valid amount are counted.

## How to run

1. Install the packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Start the API:

   ```powershell
   python -m uvicorn main:app --reload
   ```

3. Open `index.html` in the browser, choose `sample_orders.csv`
   and click Upload.

   API docs are available at http://127.0.0.1:8000/docs

## Example result

For the included `sample_orders.csv` (10 rows), the API returns:

- Completed orders: 7
- Total amount: ₹38,650
- Category totals: Electronics ₹22,000, Furniture ₹13,000, Grocery ₹3,650
- Top category: Electronics

## Error handling

- Non-CSV file → `Only CSV files are allowed`
- Missing columns → `CSV must have category, amount and status columns`

## Note

This is a learning project built step by step. AI tools were used for
guidance and code patterns; the code was typed, tested and debugged
by me, and I can explain how each part works.