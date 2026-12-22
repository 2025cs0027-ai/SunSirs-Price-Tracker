
from flask import Flask, jsonify, send_file, send_from_directory
from openpyxl import load_workbook
from pathlib import Path

app = Flask(__name__, static_folder="frontend", static_url_path="/frontend")

BASE_DIR = Path(__file__).resolve().parent
EXCEL_FILE = BASE_DIR / "data" / "price_history.xlsx"
FRONTEND_DIR = BASE_DIR / "frontend"


# Display the dashboard
@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


# Return price history as JSON
@app.route("/api/prices")
def get_prices():

    if not EXCEL_FILE.exists():
        return jsonify({
            "error": "Price history file not found"
        }), 404

    workbook = load_workbook(EXCEL_FILE, data_only=True)
    sheet = workbook.active

    records = []

    for row in sheet.iter_rows(min_row=2, values_only=True):

        reporting_date, material, price, unit, source_url = row

        if not reporting_date or not material:
            continue

        records.append({
            "date": reporting_date.isoformat()
                    if hasattr(reporting_date, "isoformat")
                    else str(reporting_date),
            "material": material,
            "price": price,
            "unit": unit,
            "source_url": source_url
        })

    workbook.close()

    return jsonify(records)


# Download Excel file
@app.route("/download-excel")
def download_excel():

    if not EXCEL_FILE.exists():
        return jsonify({
            "error": "Price history file not found"
        }), 404

    return send_file(
        EXCEL_FILE,
        as_attachment=True,
        download_name="SunSirs_Price_History.xlsx"
    )


if __name__ == "__main__":
    app.run(debug=True)
