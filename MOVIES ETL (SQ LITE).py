
# etl_movies.py

import pandas as pd
import sqlite3

# Step 1: Extract
df = pd.read_csv("movies.csv")

# Step 2: Transform
df = df[['Title', 'Genre', 'IMDB_Rating', 'Director']]
df.dropna(inplace=True)
df.loc[:, 'Genre'] = df['Genre'].str.title()

# Step 3: Load
conn = sqlite3.connect("movies.db")
df.to_sql("movies", conn, if_exists="replace", index=False)
conn.close()

print("Movies ETL pipeline complete")
