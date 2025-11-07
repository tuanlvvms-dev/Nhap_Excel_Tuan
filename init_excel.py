import os
import pandas as pd


def main() -> None:
	p = os.path.join(os.path.dirname(__file__), "data.xlsx")
	cols = ["Name", "Email", "Age", "Notes", "Timestamp"]
	df = pd.DataFrame(columns=cols)
	os.makedirs(os.path.dirname(p), exist_ok=True)
	df.to_excel(p, index=False, sheet_name="Data")
	print(f"Created: {p}")


if __name__ == "__main__":
	main()


