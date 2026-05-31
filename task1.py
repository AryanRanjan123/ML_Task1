import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Select countries
countries = ['India', 'China', 'United States']

# Filter dataset
filtered = df[df['Country Name'].isin(countries)]

# Population data for 2020
population = filtered['2020']

# Country names
country_names = filtered['Country Name']

# Create bar chart
plt.bar(country_names, population)

# Add labels
plt.title("Population Distribution (2020)")
plt.xlabel("Country")
plt.ylabel("Population")

# Show graph
plt.show()