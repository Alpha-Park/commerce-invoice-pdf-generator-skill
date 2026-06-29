import os
from typing import List, Dict, Any, Optional

class InvoiceGeneratorClient:
    """
    Production-grade tax calculator and invoice formatter.
    Computes regional US Sales Taxes and compiles itemized invoice grids.
    """
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("INVOICE_API_KEY")

    def generate_invoice(
        self,
        merchant: Dict[str, Any],
        customer: Dict[str, Any],
        items: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Calculates subtotals, applies state sales tax, and generates invoice layouts.
        """
        subtotal = 0.0
        grid_lines = []

        # 1. Subtotal loop
        for item in items:
            desc = item.get("description", "Product")
            price = float(item.get("unit_price", 0.0))
            qty = int(item.get("quantity", 0))
            
            line_total = price * qty
            subtotal += line_total
            grid_lines.append(f"| {desc:<25} | {qty:<8} | ${price:<10.2f} | ${line_total:<10.2f} |")

        # 2. Tax logic depending on State Code
        state = customer.get("state_code", "OTHER").upper().strip()
        tax_rates = {
            "CA": 0.0825,
            "NY": 0.08875,
            "TX": 0.0625,
            "FL": 0.060
        }
        
        rate = tax_rates.get(state, 0.05)
        tax = round(subtotal * rate, 2)
        grand_total = round(subtotal + tax, 2)

        # 3. Compile clean layout template
        invoice_layout = (
            f"============================================================\n"
            f"INVOICE FROM: {merchant.get('name')}\n"
            f"Tax ID: {merchant.get('tax_id')}\n"
            f"------------------------------------------------------------\n"
            f"BILL TO: {customer.get('name')}\n"
            f"Address: {customer.get('address', 'N/A')}\n"
            f"State Code: {state} (Applied Tax Rate: {rate*100:.3f}%)\n"
            f"------------------------------------------------------------\n"
            f"| Description               | Qty      | Unit Price | Line Total |\n"
            f"|---------------------------|----------|------------|------------|\n"
            + "\n".join(grid_lines) + "\n"
            f"------------------------------------------------------------\n"
            f"SUBTOTAL:                                         ${subtotal:.2f}\n"
            f"TAX AMOUNT:                                       ${tax:.2f}\n"
            f"GRAND TOTAL:                                      ${grand_total:.2f}\n"
            f"============================================================"
        )

        return {
            "subtotal": round(subtotal, 2),
            "tax_amount": tax,
            "grand_total": grand_total,
            "formatted_invoice_text": invoice_layout
        }
