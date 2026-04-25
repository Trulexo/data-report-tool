import pandas as pd

# Show the welcome menu
print("========================================")
print("       AUTOMATED DATA REPORT TOOL")
print("========================================")
print("What would you like to do?")
print("1 - Run full report")
print("2 - Just clean the data")
print("3 - Just view the summary")
print("========================================")

choice = input("Enter your choice (1, 2, 3): ")

if choice not in ["1", "2", "3"]:
    print("Invalid choice. Please enter 1, 2, or 3.")
    exit()

# Ask the user which file to open
filepath = input("Enter the path to your CSV file: ")

# Try to read the file
try:
    df = pd.read_csv(filepath)
    print("File loaded successfully!")
except FileNotFoundError:
    print("Error: File not found. Please check the file path and try again.")
    exit()

# Always clean the data first
df = df.drop_duplicates()
df = df.dropna(how='all')

# Option 1 - Full report
if choice == "1":
    print("\n--- Original Data ---")
    print(df)
    print("\n--- Data Summary ---")
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("\n--- Number Column Stats ---")
    print(df.describe())
    df.to_excel("Clean_report.xlsx", index=False)
    print("\n--- Clean report saved as Excel file! ---")
    answer = input("\nDo you want to export a text summary? (yes/no): ")
    if answer == "yes":
        with open("summary.txt", "w") as f:
            f.write("DATA REPORT SUMMARY\n")
            f.write("=" * 30 + "\n\n")
            f.write(f"Total rows: {len(df)}\n")
            f.write(f"Total columns: {len(df.columns)}\n")
            f.write(f"Columns: {', '.join(df.columns.tolist())}\n\n")
            f.write("Number Column Stats:\n")
            f.write(df.describe().to_string())
        print("Text summary saved as summary.txt!")
    else:
        print("No text summary exported.")

# Option 2 - Just clean
elif choice == "2":
    df.to_excel("Clean_report.xlsx", index=False)
    print("\n--- Data cleaned and saved as Clean_report.xlsx! ---")

# Option 3 - Just summary
elif choice == "3":
    print("\n--- Data Summary ---")
    print("Total rows:", len(df))
    print("Total columns:", len(df.columns))
    print("\n--- Number Column Stats ---")
    print(df.describe())

