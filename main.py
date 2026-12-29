from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import csv
import io

app = FastAPI(title = "Report Automation API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Report Automation API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/reports/upload")
async def upload_report(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    content = await file.read()
    text = content.decode("utf-8")
    reader = csv.DictReader(io.StringIO(text))

    required_columns = {"category", "amount", "status"}
    if not required_columns.issubset(reader.fieldnames or []):
        raise HTTPException(status_code=400, detail="CSV must have category, amount and status columns")

    rows = list(reader)
    completed_orders = 0 
    total_amount = 0 
    category_totals = {}
    for row in rows:
        # Status check
        status = row["status"].strip().lower()
        if status != "completed":
            continue
        # Convert Amount to integer
        try:
            amount = int(row["amount"].strip())
        except ValueError:
            continue
        # 3. Category me jodna
        category = row["category"].strip()
        category_totals[category] = category_totals.get(category, 0) + amount

        completed_orders += 1
        total_amount += amount

    top_category = max(category_totals, key=category_totals.get) if category_totals else None

    return {"completed_orders": completed_orders,"total_amount":total_amount, "category_totals": category_totals, "top_category": top_category}

