import csv 
from pathlib import Path
def calculate_total(total,amount):
    return total+amount
def calculate_average(total,count):
    return total / count if count > 0 else 0

def validate_transaction(customer_name, product_name, amount):
    customer_valid = validate_row(customer_name)
    product_valid = validate_row(product_name)
    amount_valid = amount is not None
    
    return customer_valid, product_valid, amount_valid

def validate_row(value):
    return value.strip() != ""
def parse_amount(value):
    try:
        return float(value)
    except ValueError:
        return None

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
file_paths = [DATA_DIR / "muz_retail_sales.csv"]
for file_path in file_paths:
    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            data = csv.reader(file)
            header = next(data)
            expected_columns = len(header)
            total = 0
            count = 0
            amounts = []
            invalid_count = 0
            rejected_rows = []
            rejected_reason = {
                "missing_customer_name" : 0 ,
                "missing_product_name" : 0,
                "invalid_amount" : 0,
                "malformed_row" : 0,
                "duplicate_transaction": 0,  
                }
            seen_ids = set()
            clean_rows = []
            for row in data:
                if len(row) != expected_columns:
                    invalid_count += 1
                    rejected_rows.append(row)
                    rejected_reason["malformed_row"] += 1
                    continue    
                customer_name = row[2]
                product_name = row[3]
                amount = parse_amount(row[7])
                customer_valid, product_valid, amount_valid = validate_transaction(customer_name, product_name, amount)
                if not customer_valid:
                    rejected_reason["missing_customer_name"] += 1
                if not product_valid:
                    rejected_reason["missing_product_name"] += 1

                if not amount_valid:
                    print("Invalid Amount: ",row[7])
                    rejected_reason["invalid_amount"] += 1
                if  not customer_valid or  not product_valid or not amount_valid:
                    invalid_count += 1
                    rejected_rows.append(row)
                    continue
                transaction_id = row[0].strip()
                if transaction_id in seen_ids:
                    rejected_reason["duplicate_transaction"] += 1
                    invalid_count += 1
                    rejected_rows.append(row)
                    continue
                seen_ids.add(transaction_id)
                clean_rows.append(row)
                amounts.append(amount)
                total = calculate_total(total,amount)
                print(f"{customer_name} | ${amount}")
                count += 1
            average = calculate_average(total,count)
            if amounts:
                highest = max(amounts)
                lowest = min(amounts)
                print(f"Highest Transaction: {highest:.2f}")
                print(f"Lowest Transaction: {lowest:.2f}")
                print(f"Average Transaction Value: {average:.2f}")
            else:
                print("No valid Transaction found")
            print(f"Total Sales: {total:.2f}")
            print(f"Number of Transactions: {count}")
            print(f"Invalid Transactions: {invalid_count}")
            print("Rejected rows:", len(rejected_rows))
            print("First rejected row:", rejected_rows[0] if rejected_rows else "No rejected rows")
            print("Rejected count matches:", invalid_count == len(rejected_rows))

            rejected_file = OUTPUT_DIR / f"{file_path.stem}_rejected.csv"
            with open(rejected_file, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(rejected_rows)
            clean_file = OUTPUT_DIR / f"{file_path.stem}_clean.csv"
            with open(clean_file, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(header)
                writer.writerows(clean_rows)
            print("Rejected Reasons: ",rejected_reason)
    except FileNotFoundError:
        print(f"{file_path} is not found anywhere")