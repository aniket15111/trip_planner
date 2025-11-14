import pandas as pd

def clean_places_df(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans raw places dataset and returns processed dataframe."""
    
    # Drop duplicates
    df = df.drop_duplicates(subset=["name"])
    
    # Clean tags: ensure string -> list
    df["tags"] = df["tags"].apply(lambda x: [t.strip().lower() for t in str(x).split(",")])
    
    # Convert best months to list
    df["best_months"] = df["best_months"].apply(lambda x: [m.strip() for m in str(x).split(",")])
    
    # Convert cost and rating to numeric
    df["avg_cost"] = pd.to_numeric(df["avg_cost"], errors="coerce")
    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

    # Fill missing values
    df["rating"] = df["rating"].fillna(df["rating"].mean())
    df["avg_cost"] = df["avg_cost"].fillna(df["avg_cost"].median())

    return df


def save_cleaned_data(input_path="data/raw/places_raw.csv", output_path="data/processed/places_cleaned.csv"):
    """Full pipeline: load raw -> clean -> save processed."""
    
    df = pd.read_csv(input_path)
    df_clean = clean_places_df(df)
    df_clean.to_csv(output_path, index=False)
    print(f"Saved cleaned dataset to {output_path}")
