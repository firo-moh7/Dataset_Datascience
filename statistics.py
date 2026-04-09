train_df = pd.read_csv("Titanic-Dataset.csv")

print("\n========== STEP 1: EXPLORATION ==========")

# First 5 rows
print("\nFirst 5 Rows:")
print(train_df.head())

# Dataset information
print("\nDataset Info:")
print(train_df.info())

# Statistical summary
print("\nStatistical Summary:")
print(train_df.describe())


# =========================================
# STEP 2: DATA CLEANING
# =========================================

# Fill missing Age values with median
train_df["Age"] = train_df["Age"].fillna(train_df["Age"].median())

# Fill missing Embarked values with mode
train_df["Embarked"] = train_df["Embarked"].fillna(train_df["Embarked"].mode()[0])
# Drop Cabin column
train_df = train_df.drop("Cabin", axis=1)

# Remove duplicate rows
train_df = train_df.drop_duplicates()

print("\n========== STEP 2: CLEANING ==========")
print("Missing values after cleaning:")
print(train_df.isnull().sum())


# =========================================
# STEP 3: DATA ANALYSIS
# =========================================

print("\n========== STEP 3: ANALYSIS ==========")

# Survival rate by gender
survival_by_gender = train_df.groupby("Sex")["Survived"].mean()
print("\nSurvival Rate by Gender:")
print(survival_by_gender)

# Survival rate by class
survival_by_class = train_df.groupby("Pclass")["Survived"].mean()
print("\nSurvival Rate by Class:")
print(survival_by_class)

# Average age per class
average_age_per_class = train_df.groupby("Pclass")["Age"].mean()
print("\nAverage Age per Class:")
print(average_age_per_class)

# Create age groups
train_df["AgeGroup"] = pd.cut(
    train_df["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=["Child", "Teen", "Young Adult", "Adult", "Senior"]
)

# Survival rate by age group
survival_by_age_group = train_df.groupby("AgeGroup")["Survived"].mean()
print("\nSurvival Rate by Age Group:")
print(survival_by_age_group)


# =========================================
# STEP 4: FILTERING
# =========================================

print("\n========== STEP 4: FILTERING ==========")
# Female passengers who survived
female_survivors = train_df[
    (train_df["Sex"] == "female") &
    (train_df["Survived"] == 1)
]

print("\nFemale Survivors:")
print(female_survivors.head())
print("Number of Female Survivors:", len(female_survivors))

# Children who survived
children_survivors = train_df[
    (train_df["Age"] < 12) &
    (train_df["Survived"] == 1)
]

print("\nChildren Who Survived:")
print(children_survivors.head())
print("Number of Child Survivors:", len(children_survivors))

# First-class passengers who survived
first_class_survivors = train_df[
    (train_df["Pclass"] == 1) &
    (train_df["Survived"] == 1)
]
print("\n1st Class Survivors:")
print(first_class_survivors.head())
print("Number of 1st Class Survivors:", len(first_class_survivors))


# =========================================
# STEP 5: INSIGHTS
# =========================================

print("\n========== STEP 5: INSIGHTS ==========")

print("1. Females were more likely to survive than males.")
print("2. Passenger class strongly affected survival. 1st class had the highest survival rate.")
print("3. Children were more likely to survive than adults, suggesting they were prioritized.")
print("4. Female passengers in 1st class had the highest survival rate.")
