# Clean customer names and add 10% GST
orders = [
    ("  aDITYA   gautam ", "100"),
    ("PRIYA SHARMA", "$49.90"),
    ("  john   o'brien", "1,250"),
    ("mARY-jane   smith  ", " 80.50 "),
    ("li", "$0"),
]

for raw_name, raw_amount in orders:
    # Clean the name
    cleaned_name = raw_name.strip().title()
    
    # Clean the amount
    cleaned_amount = raw_amount.replace("$", "").replace(",", "").strip()
    
    try:
        amount = float(cleaned_amount)
    except ValueError:
        print(f"Invalid amount for {cleaned_name}: {raw_amount}")
        continue
    
    # Add 10% GST
    gst_amount = amount * 1.10
    
    print(f"{cleaned_name}: ${gst_amount:.2f} (including GST)")