import pandas as pd

# =========================================
# PART 1: CREATE YOUR OWN DATASET
# =========================================

student_data = {
    "Name": [
        "Abel", "Sara", "John", "Mimi", "David",
        "Ruth", "Noah", "Liya", "Sam", "Helen",
        "Mark", "Betty", "Chris", "Eden", "Nathan"
    ],

    "Age": [
        19, 20, 18, 21, 22,
        20, 19, 18, 23, 21,
        22, 20, 19, 18, 24
    ],

    "Department": [
        "CS", "Math", "Physics", "CS", "Biology",
        "Math", "CS", "Physics", "Biology", "Math",
        "CS", "Biology", "Physics", "Math", "CS"
    ],

    "Score": [
       88, 92, 75, 90, 85,
        78, 95, 80, 73, 89,
        91, 76, 84, 87, 93
    ],

    "Passed": [
        "Yes", "Yes", "Yes", "Yes", "Yes",
        "Yes", "Yes", "Yes", "No", "Yes",
        "Yes", "No", "Yes", "Yes", "Yes"
    ]
}

custom_index = [
    "S1", "S2", "S3", "S4", "S5",
    "S6", "S7", "S8", "S9", "S10",
    "S11", "S12", "S13", "S14", "S15"
]

students_df = pd.DataFrame(student_data, index=custom_index)

print("========== PART 1: CUSTOM DATASET ==========")
print(students_df)
