import csv
from datetime import datetime

# Map teams to countries (extend as needed)
TEAM_LOGO = {
    "PSV": "https://www.meltinis.dk/wp-content/uploads/football_logos/PSV Eindhoven.png",
    "Athletic Club": "https://www.meltinis.dk/wp-content/uploads/football_logos/Athletic Bilbao.png",
    "Real Madrid": "https://www.meltinis.dk/wp-content/uploads/football_logos/Real Madrid.png",
    "Benfica": "https://www.meltinis.dk/wp-content/uploads/football_logos/SL Benfica.png",
    "Juventus": "https://www.meltinis.dk/wp-content/uploads/football_logos/Juventus FC.png",
    "Tottenham": "https://www.meltinis.dk/wp-content/uploads/football_logos/Tottenham Hotspur.png",
    "Olympiacos": "https://www.meltinis.dk/wp-content/uploads/football_logos/Olympiacos Piraeus.png",
    "Slavia Praha": "https://www.meltinis.dk/wp-content/uploads/football_logos/SK Slavia Prague.png",
    "Paris": "https://www.meltinis.dk/wp-content/uploads/football_logos/Paris Saint-Germain.png",
    "Bayern München": "https://www.meltinis.dk/wp-content/uploads/football_logos/Bayern Munich.png",
    "Liverpool": "https://www.meltinis.dk/wp-content/uploads/football_logos/Liverpool FC.png",
    "Ajax": "https://www.meltinis.dk/wp-content/uploads/football_logos/Ajax Amsterdam.png",
    "Club Brugge": "https://www.meltinis.dk/wp-content/uploads/football_logos/Club Brugge KV.png",
    "Copenhagen": "https://www.meltinis.dk/wp-content/uploads/football_logos/FC Copenhagen.png",
    "Man City": "https://www.meltinis.dk/wp-content/uploads/football_logos/Manchester City.png",
    "Frankfurt": "https://www.meltinis.dk/wp-content/uploads/football_logos/Eintracht Frankfurt.png",
    "Sporting CP": "https://www.meltinis.dk/wp-content/uploads/football_logos/Sporting CP.png",
    "Newcastle": "https://www.meltinis.dk/wp-content/uploads/football_logos/Newcastle United.png",
    "Atalanta": "https://www.meltinis.dk/wp-content/uploads/football_logos/Atalanta BC.png",
    "Kairat Almaty": "https://www.meltinis.dk/wp-content/uploads/football_logos/Kairat Almaty.png",
    "Inter": "https://www.meltinis.dk/wp-content/uploads/football_logos/Inter Milan.png",
    "Chelsea": "https://www.meltinis.dk/wp-content/uploads/football_logos/Chelsea FC.png",
    "Atleti": "https://www.meltinis.dk/wp-content/uploads/football_logos/Atlético de Madrid.png",
    "Bodø/Glimt": "https://www.meltinis.dk/wp-content/uploads/football_logos/FK BodøGlimt.png",
    "Marseille": "https://www.meltinis.dk/wp-content/uploads/football_logos/Olympique Marseille.png",
    "Galatasaray": "https://www.meltinis.dk/wp-content/uploads/football_logos/Galatasaray.png",
    "Pafos": "https://www.meltinis.dk/wp-content/uploads/football_logos/Pafos.png",
    "Union SG": "https://www.meltinis.dk/wp-content/uploads/football_logos/Union Saint-Gilloise.png",
    "Qarabag": "",
    "Arsenal": "https://www.meltinis.dk/wp-content/uploads/football_logos/Arsenal FC.png",
    "Leverkusen": "https://www.meltinis.dk/wp-content/uploads/football_logos/Bayer 04 Leverkusen.png",
    "Villarreal": "https://www.meltinis.dk/wp-content/uploads/football_logos/Villarreal CF.png",
    "Napoli": "https://www.meltinis.dk/wp-content/uploads/football_logos/SSC Napoli.png",
    "Monaco": "https://www.meltinis.dk/wp-content/uploads/football_logos/AS Monaco.png",
    "B. Dortmund": "https://www.meltinis.dk/wp-content/uploads/football_logos/Borussia Dortmund.png",
    "Barcelona": "https://www.meltinis.dk/wp-content/uploads/football_logos/FC Barcelona.png",
    "Kairat Almaty": "",
    "Pafos": ""
}

def team_photo(name):
    return name.replace(" ", "").replace(".", "").replace("ø", "o").replace("ü", "u").replace("ä", "a").replace("é", "e").lower() + ".jpg"

def stadium_photo(stadium):
    return stadium.replace(" ", "").replace(".", "").replace("ø", "o").replace("ü", "u").replace("ä", "a").replace("é", "e").lower() + ".jpg"

def get_match_type(round_number):
    # Adjust as needed
    if round_number in range(1, 9):
        return "League Phase Round " + str(round_number)
    elif round_number == 9 or round_number == 10:
        return "Knockout Play-off"
    # Add mapping for later stages as you expand the script
    else:
        return "League Phase"

with open("KO-champions-league-2025.csv", newline='', encoding='utf-8') as source_csv, \
     open("CL25schedule.csv", "w", newline='', encoding='utf-8') as target_csv:

    reader = csv.DictReader(source_csv)
    fieldnames = [
        "play_date","home_team","away_team","stadium","match_type",
        "home_team_photo","home_team_flag","home_team_link",
        "home_team_group","home_team_group_order","home_team_is_real",
        "away_team_photo","away_team_flag","away_team_link",
        "away_team_group","away_team_group_order","away_team_is_real","stadium_photo"
    ]
    writer = csv.DictWriter(target_csv, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
    writer.writeheader()

    group_order = 1  # Running number
    for row in reader:
        home = row["Home Team"].strip()
        away = row["Away Team"].strip()
        if not home or not away:
            continue  # Skip empty rows
        stadium = row["Location"].strip()
        round_number = int(row["Round Number"]) if row["Round Number"].isdigit() else 1

        writer.writerow({
            "play_date": datetime.strptime(row["Date"], "%d/%m/%Y %H:%M").strftime("%Y-%m-%d %H:%M:%S"),
            "home_team": home,
            "away_team": away,
            "stadium": stadium,
            "match_type": get_match_type(round_number),
            "home_team_photo": team_photo(home),
            "home_team_flag": TEAM_LOGO.get(home, ""),
            "home_team_link": "",
            "home_team_group": "A",  # Adjust as needed for later stages
            "home_team_group_order": group_order,
            "home_team_is_real": 1,  # Adjust for real/fake teams in knockout rounds as needed
            "away_team_photo": team_photo(away),
            "away_team_flag": TEAM_LOGO.get(away, ""),
            "away_team_link": "",
            "away_team_group": "A",
            "away_team_group_order": group_order + 1,
            "away_team_is_real": 1,  # Adjust for real/fake teams
            "stadium_photo": stadium_photo(stadium)
        })
        group_order += 2

print("Finished building the target CSV file!")