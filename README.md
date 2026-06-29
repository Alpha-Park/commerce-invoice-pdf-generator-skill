# Commerce Invoice Layout & PDF Compiler Skill

This repository contains the **Commerce Invoice Layout & PDF Compiler Skill** — an agent configuration skill config (`skill.json`), a production-ready Python SDK client (`invoice_generator.py`), and executable verification tests. It is designed to compile itemized invoice line items, dynamically calculate regional US state sales tax rates, and output clean invoice text layout summaries.

---

## 🚀 Capabilities

* **Regional US State Taxes:** Accounts for distinct rates automatically (CA 8.25%, NY 8.875%, TX 6.25%, FL 6.0%) or fallback (5.0%).
* **Structured Grid Alignments:** Formats descriptions, quantities, unit pricing, and sums into clean text grids.
* **Accounting Outputs:** Prepares detailed accounting values (subtotals, tax rates, grand totals) for ERP integrations.

---

## 🛠️ Setup & Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 💻 SDK Usage Reference

```python
from invoice_generator import InvoiceGeneratorClient

client = InvoiceGeneratorClient()

invoice = client.generate_invoice(
    merchant={"name": "GenPark AI", "tax_id": "88-123"},
    customer={"name": "Alice", "state_code": "CA"},
    items=[{"description": "Speaker", "unit_price": 100, "quantity": 1}]
)

print(invoice["formatted_invoice_text"])
```

---

## 📜 License
This project is licensed under the MIT License.
