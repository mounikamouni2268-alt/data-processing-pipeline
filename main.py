import pandas as pd
import logging

INPUT_FILE = "sample_input.csv"
OUTPUT_FILE = "sample_output.csv"

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def main():
    logging.info("Data Processing Pipeline Started")
    df = pd.read_csv(INPUT_FILE)
    logging.info(f"Rows before cleaning: {len(df)}")
    df = df.drop_duplicates()
    df = df.dropna()
    logging.info(f"Rows after cleaning: {len(df)}")
    df.to_csv(OUTPUT_FILE, index=False)
    print(df)
    logging.info("Pipeline Completed")

if __name__ == "__main__":
    main()


