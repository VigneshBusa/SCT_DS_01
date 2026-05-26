import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = 'API_SP.POP.TOTL_DS2_en_excel_v2_250151.xls'

# Read Excel file
data = pd.read_excel(file_path, skiprows=3)

# Select latest population data (2024)
population = data['2024']

# Remove missing values
population = population.dropna()

# Create histogram
plt.figure(figsize=(10,6))
plt.hist(population, bins=20)

# Titles and labels
plt.title('Distribution of Country Populations (2024)')
plt.xlabel('Population')
plt.ylabel('Number of Countries')

# Show graph
plt.show()
