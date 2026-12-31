from urllib.request import urlretrieve
import os

url = "https://raw.githubusercontent.com/Wunmi-O/Superstore/master/SampleSuperstore.csv"
os.makedirs("data", exist_ok=True)
destination = "data/SampleSuperstore.csv"
print("Downloading dataset...")
urlretrieve(url, destination)
print(f"Dataset saved to {destination}")
