
import pandas as pd

# Load complete dataset
df = pd.read_csv("bakery.csv")

# Sort dataset by Unit Price
sorted_df = df.sort_values(
    by="Unit_Price_INR",
    ascending=True,
    na_position="last"
)

# Display sorted dataset
print(sorted_df.to_string(index=False))

# Save sorted dataset
sorted_df.to_csv("sorted_bakery.csv", index=False)

print("\nDataset sorted successfully!")
