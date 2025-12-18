# 1️⃣ Import libraries
# import pandas as pd
# import requests

# # 2️⃣ Save API key
# API_KEY = "25ab8e28"

# # 3️⃣ Read CSV files
# movies_df = pd.read_csv("movies.csv")
# ratings_df = pd.read_csv("ratings.csv")

# print("Movies loaded:", movies_df.shape)
# print("Ratings loaded:", ratings_df.shape)

# # 4️⃣ TEST OMDb API (ADD THIS PART)
# movie_title = "Titanic"

# url = f"http://www.omdbapi.com/?t={movie_title}&apikey={API_KEY}"
# response = requests.get(url)
# data = response.json()

# print(data)


# ===============================
# STEP 10: Fetch OMDb data for movies
# ===============================

# # 1️⃣ Import required libraries
# import pandas as pd
# import requests
# import re

# # 2️⃣ OMDb API key
# API_KEY = "25ab8e28"

# # 3️⃣ Read CSV files
# movies_df = pd.read_csv("movies.csv")
# ratings_df = pd.read_csv("ratings.csv")

# print("Movies loaded:", movies_df.shape)
# print("Ratings loaded:", ratings_df.shape)

# # 4️⃣ Function to fetch movie details from OMDb
# def fetch_movie_details(title):
#     url = f"http://www.omdbapi.com/?t={title}&apikey={API_KEY}"
    
#     try:
#         response = requests.get(url, timeout=10)
#         data = response.json()

#         if data.get("Response") == "True":
#             return {
#                 "director": data.get("Director"),
#                 "plot": data.get("Plot"),
#                 "box_office": data.get("BoxOffice")
#             }
#         else:
#             return {
#                 "director": None,
#                 "plot": None,
#                 "box_office": None
#             }

#     except Exception as e:
#         print(f"Error fetching data for {title}: {e}")
#         return {
#             "director": None,
#             "plot": None,
#             "box_office": None
#         }

# # 5️⃣ Test API call for first 5 movies only
# print("\nFetching OMDb data for first 5 movies:\n")

# for title in movies_df["title"].head(5):
#     # Remove year like (1995) from title
#     clean_title = re.sub(r"\s\(\d{4}\)", "", title)

#     details = fetch_movie_details(clean_title)
#     print(clean_title, "->", details)


# 1️⃣ Import libraries
import pandas as pd
import requests
import re

# 2️⃣ OMDb API key
API_KEY = "25ab8e28"

# 3️⃣ Read CSV files
movies_df = pd.read_csv("movies.csv")
ratings_df = pd.read_csv("ratings.csv")

print("Movies loaded:", movies_df.shape)
print("Ratings loaded:", ratings_df.shape)

# ✅ 4️⃣ ADD THESE LINES HERE
movies_df["director"] = None
movies_df["plot"] = None
movies_df["box_office"] = None

# 5️⃣ Function to fetch OMDb details
def fetch_movie_details(title):
    url = f"http://www.omdbapi.com/?t={title}&apikey={API_KEY}"
    response = requests.get(url, timeout=10)
    data = response.json()

    if data.get("Response") == "True":
        return {
            "director": data.get("Director"),
            "plot": data.get("Plot"),
            "box_office": data.get("BoxOffice")
        }
    else:
        return {
            "director": None,
            "plot": None,
            "box_office": None
        }

# 6️⃣ Loop to enrich movie data
for index, row in movies_df.head(10).iterrows():
    clean_title = re.sub(r"\s\(\d{4}\)", "", row["title"])
    details = fetch_movie_details(clean_title)

    movies_df.at[index, "director"] = details["director"]
    movies_df.at[index, "plot"] = details["plot"]
    movies_df.at[index, "box_office"] = details["box_office"]

# 7️⃣ Verify output
print("\nEnriched movie data:")
print(movies_df.head(10))

from sqlalchemy import create_engine

# Create SQLite database connection
engine = create_engine("sqlite:///movies.db")
# Load movies data (only first 10 enriched rows for now)
movies_df.head(10).to_sql(
    "movies",
    con=engine,
    if_exists="replace",
    index=False
)

# Load ratings data
ratings_df.to_sql(
    "ratings",
    con=engine,
    if_exists="replace",
    index=False
)

print("✅ Data successfully loaded into SQLite database")
