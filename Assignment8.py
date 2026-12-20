#1. Extract only the first name of each political leader
political_leader['leader_first_name'] = (
    political_leader['political_leader']
    .str.split()
    .str[0]
)
print(political_leader[['political_leader', 'leader_first_name']])


#2. Extract the four-digit year into power_start_year
political_leader['power_start_year'] = pd.to_numeric(
    political_leader['political_leader']
    .str.extract(r'(\d{4})')[0],
    errors='coerce'
)
print(political_leader)


#3. Calculate years_in_power using 2026
political_leader['years_in_power'] = (
    2026 - political_leader['power_start_year']
)
print(political_leader[['power_start_year', 'years_in_power']])


#4. Create leader_experience categories
def experience(years):
    if pd.isna(years):
        return 'Unknown'
    elif years < 5:
        return 'Beginner'
    elif years <= 10:
        return 'Intermediate'
    else:
        return 'Experienced'

political_leader['leader_experience'] = (
    political_leader['years_in_power'].apply(experience)
)
print(political_leader)


#5. Display all Indian billionaire records
india_billionaires = billionaire[
    billionaire['country_long'] == 'India'
]
print(india_billionaires)


#6. Count billionaire records in each continent
continent_count = billionaire.groupby(
    'continent'
).size().reset_index(name='billionaire_count')
print(continent_count)


#7. Find the top 5 countries by billionaire record count
top_5_countries = (
    billionaire['country_long']
    .value_counts()
    .head(5)
)
print(top_5_countries)


#8. Create is_top_10_military column
political_leader['is_top_10_military'] = (
    political_leader['military_rank']
    .between(1, 10)
    .fillna(False)
    .astype(int)
)
print(political_leader)


#9. Find leaders whose current tenure started after 2020
leaders_after_2020 = political_leader[
    political_leader['power_start_year'] > 2020
]
print(leaders_after_2020)


#10. Find the continent with the lowest average military rank
avg_rank = political_leader.groupby(
    'continent'
)['military_rank'].mean()

lowest_rank = avg_rank.idxmin()

print("Continent:", lowest_rank)
print("Average Military Rank:", avg_rank.min())


#11. Create city_country by joining city and country_long
billionaire['city_country'] = (
    billionaire['city'].fillna('') + ', ' +
    billionaire['country_long'].fillna('')
)
print(billionaire[['city', 'country_long', 'city_country']])


#12. Count the number of unique political leader names
unique_leaders = political_leader[
    'political_leader'
].nunique()

print("Unique Political Leaders:", unique_leaders)


#13. Display all records where currency is USD
usd_records = billionaire[
    billionaire['currency'].str.upper() == 'USD'
]
print(usd_records)


#14. Create leader_tenure_group
def tenure_group(years):
    if pd.isna(years):
        return 'Unknown'
    elif years < 5:
        return 'Short'
    elif years <= 10:
        return 'Medium'
    else:
        return 'Long'

political_leader['leader_tenure_group'] = (
    political_leader['years_in_power'].apply(tenure_group)
)
print(political_leader)


#15. Export the final engineered dataset to CSV
political_leader.to_csv(
    'final_engineered_dataset.csv',
    index=False
)
print("Dataset exported successfully!")








