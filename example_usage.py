import sys
from invoice_generator import InvoiceGeneratorClient

def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        
    print("=== Commerce Invoice Layout Generator Verification ===")
    client = InvoiceGeneratorClient()

    merchant = {
        "name": "GenPark AI Solutions Inc.",
        "tax_id": "US-8890123-X"
    }

    customer = {
        "name": "Bruce Wayne",
        "address": "1007 Mountain Drive, Gotham",
        "state_code": "NY" # NY tax rate is 8.875%
    }

    items = [
        {"description": "Zenith Soundbar Premium", "unit_price": 350.00, "quantity": 1},
        {"description": "Optical Audio Link Cable", "unit_price": 15.00, "quantity": 2}
    ]

    result = client.generate_invoice(merchant, customer, items)
    
    print(f"Calculated Subtotal:  ${result['subtotal']:.2f}")
    print(f"Tax Amount (NY):      ${result['tax_amount']:.2f}")
    print(f"Grand Total:          ${result['grand_total']:.2f}")
    
    print("\n--- Formatted Bill Layout Document ---")
    print(result["formatted_invoice_text"])

if __name__ == "__main__":
    main()
