# prepare_dataset.py
import pandas as pd
import random

# load your risky-only CSV
risky_df = pd.read_csv("drug_food_pairs.csv", dtype=str).fillna("")

# normalize to lowercase for consistency
risky_df['drug'] = risky_df['drug'].str.lower().str.strip()
risky_df['food'] = risky_df['food'].str.lower().str.strip()
risky_df['label'] = 1  # risky = 1

# Build lists of unique drugs and foods
drugs = risky_df['drug'].unique().tolist()
foods = risky_df['food'].unique().tolist()

# Generate synthetic safe pairs (attempt same count as risky)
safe_pairs = []
attempts = 0
while len(safe_pairs) < len(risky_df) and attempts < len(risky_df) * 10:
    d = random.choice(drugs)
    f = random.choice(foods)
    # ensure not a risky pair
    if not ((risky_df['drug'] == d) & (risky_df['food'] == f)).any():
        safe_pairs.append([d, f, 0, "No known interaction", "Safe to consume"])
    attempts += 1

safe_df = pd.DataFrame(safe_pairs, columns=['drug','food','label','reason','alternative'])

# final dataset: risky + synthetic safe
final_df = pd.concat([risky_df[['drug','food','label','reason','alternative']], safe_df], ignore_index=True)
# shuffle rows
final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)
final_df.to_csv("drug_food_interactions_simple_1000.csv", index=False)
print("Created drug_food_dataset.csv with", len(final_df), "rows")
