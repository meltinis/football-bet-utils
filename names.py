import os

# Path to your local football_logos folder
logo_folder = 'C:/Users/DUBMM/Downloads/logo'

# Base URL for your site
base_url = 'https://www.meltinis.dk/wp-content/uploads/football_logos/'

# List all files (you can filter by extension if you wish)
for filename in os.listdir(logo_folder):
    if filename.endswith('.png') or filename.endswith('.jpg') or filename.endswith('.jpeg'):  # Supports .png, .jpg, .jpeg
        print(f'{filename}: {base_url}{filename}')