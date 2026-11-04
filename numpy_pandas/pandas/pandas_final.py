import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1) Which neighbourhoods have the highest median price, and does the answer change if you drop outliers?
# 2) How many listings have no reviews, and how are they different from the rest?
# 3) How did the number of reviews per month change over time?
# 4) Is the average price different between entire homes and private rooms in each neighbourhood? (a pivot table)
# 5) Which hosts own the most listings, and what do their listings look like?

raw_listings = pd.read_csv("data/listings.csv") # useful attribute na_values=["N/A", "", "-"]
raw_reviews = pd.read_csv("data/reviews.csv")
ls = raw_listings.copy()
reviews = raw_reviews.copy()

# ---Analysing dataset---

print(ls.shape) # (rows, columns)
print(ls.head(5)) # first 5 rows
print(ls.info()) # dtypes + non-null counts
print(ls.dtypes.value_counts()) # how many columns of each type
print(ls.describe()) # numeric stats
print(ls.columns.to_list()) # all columns

print("Columns sorted by none-values percentage: ")
print(ls.isna().mean().sort_values(ascending=False))

print(ls.nunique().sort_values())

# ---Cleaning dataset based on our questions---

# choosing related columns only
related_columns = ["id", "name", "description", "neighborhood_overview", "host_id", "host_url", "host_profile_id", "host_name", "host_since", "host_listings_count", "host_total_listings_count", "neighbourhood", "neighbourhood_cleansed", "neighbourhood_group_cleansed", "property_type", "room_type", "price", "number_of_reviews", "number_of_reviews_ltm", "number_of_reviews_l30d", "number_of_reviews_ly", "reviews_per_month"]
print("Shape of the listings before relation choice: ", ls.shape)
ls = ls[related_columns]
print("After: ", ls.shape)

# dropping >90% empty columns
mostly_empty = ls.columns[ls.isna().mean()>0.9]
ls = ls.drop(columns=mostly_empty)
print("After dropping columns that are >90% empty: ", ls.shape)

# tidy names
ls.columns = ls.columns.str.strip().str.lower().str.replace(" ", "_")
ls = ls.rename(columns={"neighbourhood_cleansed": "neighbourhood"})
print(ls.columns.to_list())

# looking for duplicates
print(ls.duplicated().sum()) # fully identical rows
print("All unique ids? ", ls.id.is_unique)
print(ls[ls.duplicated("id", keep=False)]) # all rows sharing an id

# ls = ls.drop_duplicates() ; dropping duplicates if they exist
# ls = ls.drop_duplicates(subset="id", keep="first") ; keeping only the first row with the same ids

# cleaning data types of the columns
print(ls.price.sort_values(ascending=False).head(5))
print("Before cleaning: ", ls.dtypes)
ls.price = ls.price.str.replace(r"[$,]", "", regex=True).astype(float)
ls.room_type = ls.room_type.astype("category")
print("After cleaning: ", ls.dtypes)

# ---Missing values---
print(ls.isna().mean().sort_values(ascending=False))
# dropping columns which does not contain price value, since it is essential for our questions
print("Shape before dropping na prices: ", ls.shape)
ls = ls.dropna(subset=["price"])
print("Shape after dropping na prices: ", ls.shape)
# if there is no data regarding the number of reviews fill it with 0
ls["reviews_per_month"] = ls["reviews_per_month"].fillna(0)
print(ls.isna().mean().sort_values(ascending=False))

# ---Invalid values and outliers---
print(ls[ls.price <= 0])
# ls = ls[ls.price > 0] if we had some impossible values for price

# look at the distribution
print(ls.price.describe())
print(ls.price.quantile([0.01, 0.5, 0.99]))
#ls.price.plot(kind="box")
#plt.show()

# IQR rule for outliers
q1, q3 = ls["price"].quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outliers = ls[(ls["price"] < low) | (ls["price"] > high)]

# remove outliers
no_outliers = ls[ls["price"].between(low, high)]
print(ls.shape, no_outliers.shape)

# ---Looking for near duplicates---
print(ls.neighbourhood.value_counts())
print(ls.room_type.value_counts())

task1 = ls.groupby("neighbourhood")["price"].median().sort_values(ascending=False)
print(task1.head())
task1_add = no_outliers.groupby("neighbourhood")["price"].median().sort_values(ascending=False)
print(task1_add.head())
# top neighbourhoods changes if we drop outliers

task2 = ls[ls.reviews_per_month == 0].size
print(task2)

#task3 =

task4 = pd.pivot_table(ls, index="neighbourhood", columns="room_type", values="price", aggfunc="mean")
print(task4)

# 5) Which hosts own the most listings, and what do their listings look like?
task5 = reviews.merge(ls[["id", "neighbourhood"]],
                      left_on="listing_id",
                      right_on="id")
                      #how="left"
print(task5)