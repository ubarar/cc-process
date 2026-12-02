import xlrd
from datetime import datetime
from amex import amex_xls_to_transactions
from td import td_csv_to_transactions
from ing import ing_csv_to_transactions
from ing_cc import ing_cc_pdf_to_transactions
import sys

from transaction import Transaction
from categorize import load_and_validate, categorize, CategoryConfigError

def transactions2csv(transactions : list[Transaction]):
	for t in transactions:
		category = t.category or ""
		print(f"{t.date.strftime('%-d %b %Y')},{t.description.replace(',','_')},{category},{t.amount:.2f}")

def main():
	try:
		examples = load_and_validate()
	except CategoryConfigError as e:
		print(f"error: {e}", file=sys.stderr)
		sys.exit(1)

	transactions = []

	for file in sys.argv[1:]:
		if file.lower().endswith("pdf"):
			transactions += ing_cc_pdf_to_transactions(file)
		elif "NL" in file and "ING" in file:
			transactions += ing_csv_to_transactions(file)
		elif file.endswith("xls"):
			transactions += amex_xls_to_transactions(file)
		else:
			transactions += td_csv_to_transactions(file)

	for t in transactions:
		t.category = categorize(t.description, examples)

	transactions.sort()

	transactions2csv(transactions)

if __name__ == "__main__":
	main()