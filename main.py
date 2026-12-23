
import pandas as pd

def main():
    print("Data Processing Pipeline Started")
    data = {"name": ["A", "B", "C"], "value": [10, 20, 30]}
    df = pd.DataFrame(data)
    print(df)
    print("Pipeline Completed")

if __name__ == "__main__":
    main()
