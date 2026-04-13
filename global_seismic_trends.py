#!/usr/bin/env python
# coding: utf-8

# In[16]:


import requests
import pandas as pd
import os
from sqlalchemy import create_engine


# In[17]:


url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

all_records = []

for month in range(1, 13):
    start_date = f"2024-{month:02d}-01"
    
    if month == 12:
        end_date = "2025-01-01"
    else:
        end_date = f"2024-{month+1:02d}-01"
    
    params = {
        "format": "geojson",
        "starttime": start_date,
        "endtime": end_date,
        "minmagnitude": 4
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        features = data.get("features", [])
        print(f"{start_date} to {end_date} -> {len(features)} records")
        
        for feature in features:
            prop = feature.get("properties", {})
            geo = feature.get("geometry", {}).get("coordinates", [None, None, None])
            
            all_records.append({
                "id": feature.get("id"),
                "time": prop.get("time"),
                "updated": prop.get("updated"),
                "latitude": geo[1],
                "longitude": geo[0],
                "depth_km": geo[2],
                "mag": prop.get("mag"),
                "magType": prop.get("magType"),
                "place": prop.get("place"),
                "status": prop.get("status"),
                "tsunami": prop.get("tsunami"),
                "sig": prop.get("sig"),
                "net": prop.get("net"),
                "nst": prop.get("nst"),
                "dmin": prop.get("dmin"),
                "rms": prop.get("rms"),
                "gap": prop.get("gap"),
                "magError": prop.get("magError"),
                "depthError": prop.get("depthError"),
                "magNst": prop.get("magNst"),
                "locationSource": prop.get("locationSource"),
                "magSource": prop.get("magSource"),
                "types": prop.get("types"),
                "ids": prop.get("ids"),
                "sources": prop.get("sources"),
                "type": prop.get("type")
            })
    else:
        print(f"Failed for {start_date} to {end_date}: {response.status_code}")

df = pd.DataFrame(all_records)

print("\nFinal shape:", df.shape)
print(df.head())


# In[18]:


# Drop columns that are fully null if they are empty in this dataset
drop_cols = ["magError", "depthError", "magNst", "locationSource", "magSource"]
existing_drop_cols = [col for col in drop_cols if col in df.columns]
df = df.drop(columns=existing_drop_cols)

# Fill missing numeric values
if "nst" in df.columns:
    df["nst"] = df["nst"].fillna(0)

if "dmin" in df.columns:
    df["dmin"] = df["dmin"].fillna(df["dmin"].median())

if "gap" in df.columns:
    df["gap"] = df["gap"].fillna(df["gap"].median())

# Convert timestamps
df["time"] = pd.to_datetime(df["time"], unit="ms", errors="coerce")
df["updated"] = pd.to_datetime(df["updated"], unit="ms", errors="coerce")

# Derived date columns
df["year"] = df["time"].dt.year
df["month"] = df["time"].dt.month
df["day"] = df["time"].dt.day
df["hour"] = df["time"].dt.hour
df["day_of_week"] = df["time"].dt.day_name()

# Depth category
def depth_category(depth):
    if pd.isna(depth):
        return None
    if depth < 70:
        return "shallow"
    elif depth < 300:
        return "intermediate"
    else:
        return "deep"

df["depth_category"] = df["depth_km"].apply(depth_category)

# Magnitude category
def mag_category(mag):
    if pd.isna(mag):
        return None
    if mag >= 7.5:
        return "destructive"
    elif mag >= 6:
        return "strong"
    else:
        return "moderate"

df["mag_category"] = df["mag"].apply(mag_category)

# Extract country from place
df["country"] = df["place"].str.extract(r",\s*([^,]+)$")
df["country"] = df["country"].fillna(df["place"])
df["country"] = df["country"].str.strip()

# Remove duplicate ids if any
df = df.drop_duplicates(subset=["id"])

print(df.shape)
print(df.info())
print(df.isnull().sum())
print(df.head())


# In[19]:


folder_path = r"D:\global_seismic_trends\data\processed"
os.makedirs(folder_path, exist_ok=True)

file_path = os.path.join(folder_path, "earthquake_cleaned.csv")
df.to_csv(file_path, index=False)

print("File saved successfully at:")
print(file_path)


# In[20]:


from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:Rakshi%23%2434@localhost:3306/seismic_project")

df.to_sql("earthquakes", con=engine, if_exists="replace", index=False)

print("Fresh data loaded successfully!")


# In[ ]:




