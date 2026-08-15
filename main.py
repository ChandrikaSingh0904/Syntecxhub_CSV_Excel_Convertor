import pandas as pd
import os

from cleaner import clean_data
from excel_exporter import export_to_excel
from logger_config import setup_logger


def main():
    logger = setup_logger()

    input_file = "input/sample.csv"
    output_file = "output/cleaned_data.xlsx"

    try:
        # Check if input file exists
        if not os.path.exists(input_file):
            print("Error: CSV file not found.")
            logger.error("CSV file not found.")
            return

        # Read CSV file
        df = pd.read_csv(input_file)
        logger.info("CSV file loaded successfully.")

        print("CSV file loaded successfully.")

        # Clean the data
        df = clean_data(df)
        logger.info("Data cleaned successfully.")

        print("Data cleaned successfully.")

        # Export to Excel
        export_to_excel(df, output_file)
        logger.info("Excel file created successfully.")

    except Exception as e:
        print(f"An error occurred: {e}")
        logger.error(f"An error occurred: {e}")


if __name__ == "__main__":
    main()