import pandas as pd
import argparse
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def convert_csv_to_excel(input_file, output_file):

    try:
        logging.info("Reading CSV file...")
        df = pd.read_csv(input_file)

        # Handle missing values depending on column type
        for column in df.columns:
            if df[column].dtype == "object":
                df[column] = df[column].fillna("N/A")
            else:
                df[column] = df[column].fillna(0)

        # Convert Date column if it exists
        if "Date" in df.columns:
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

        # Rename column example
        if "Name" in df.columns:
            df.rename(columns={"Name": "Full_Name"}, inplace=True)

        logging.info("Saving Excel file...")
        df.to_excel(output_file, index=False)

        logging.info("Conversion successful!")

    except Exception as e:
        logging.error(f"Error occurred: {e}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="CSV to Excel Converter")

    parser.add_argument("--input", required=True, help="Input CSV file path")
    parser.add_argument("--output", required=True, help="Output Excel file path")

    args = parser.parse_args()

    convert_csv_to_excel(args.input, args.output)