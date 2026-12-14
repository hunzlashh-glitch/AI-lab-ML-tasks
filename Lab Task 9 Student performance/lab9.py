
import pandas as pd

#Load dataset
df = pd.read_csv("Dataset/student_data.csv")

#Display first five rows
print("\nFirst Five Rows:")
print(df.head())

#Display last five rows
print("\nLast Five Rows:")
print(df.tail())

#Display dataset shape
print("\nDataset Shape:")
print(df.shape)

#Display column names
print("\nColumn Names:")
print(df.columns)

#Select prediction target
target = "G3"

print("\nPrediction Target:")
print(target)

#Select candidate features
features = df.columns.drop(target).tolist()

print("\nCandidate Input Features:")
print(features)

print("\nLab 9 completed successfully!")
