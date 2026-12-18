import pandas as pd

def calculate_demographic_data(print_data=True):

    df = pd.read_csv('adult.data.csv')

    # How many people of each race
    race_count = df['race'].value_counts()

    # Average age of men
    average_age_men = round(
        df[df['sex'] == 'Male']['age'].mean(), 1
    )

    # Percentage with Bachelor's degree
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    # Higher education
    higher_education = df['education'].isin(
        ['Bachelors', 'Masters', 'Doctorate']
    )

    # Percentage with higher education earning >50K
    higher_education_rich = round(
        (df[higher_education]['salary'] == '>50K').mean() * 100, 1
    )

    # Lower education
    lower_education = ~higher_education

    # Percentage with lower education earning >50K
    lower_education_rich = round(
        (df[lower_education]['salary'] == '>50K').mean() * 100, 1
    )

    # Minimum work hours
    min_work_hours = df['hours-per-week'].min()

    # Percentage earning >50K among minimum-hour workers
    min_workers = df[df['hours-per-week'] == min_work_hours]

    rich_percentage = round(
        (min_workers['salary'] == '>50K').mean() * 100, 1
    )

    # Country with highest percentage earning >50K
    country_rich = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_total = df['native-country'].value_counts()

    highest_earning_country = (
        country_rich / country_total * 100
    ).idxmax()

    highest_earning_country_percentage = round(
        (country_rich / country_total * 100).max(), 1
    )

    # Most popular occupation for people earning >50K in India
    top_IN_occupation = df[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K')
    ]['occupation'].value_counts().idxmax()

    if print_data:
        print("Race count:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelor's degree:", percentage_bachelors)
        print("Higher education earning >50K:", higher_education_rich)
        print("Lower education earning >50K:", lower_education_rich)
        print("Minimum work hours:", min_work_hours)
        print("Rich percentage:", rich_percentage)
        print("Highest earning country:", highest_earning_country)
        print("Highest country percentage:", highest_earning_country_percentage)
        print("Top occupation in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
