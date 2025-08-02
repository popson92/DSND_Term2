import pandas as pd

# Create a sample DataFrame
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['New York', 'London', 'Paris']
})

print("Original DataFrame:")
print(df)
print("\n" + "="*40 + "\n")

# Convert DataFrame to iterable dictionary (most common approach)
# Method 1: to_dict('records') - Creates a list of dictionaries
records = df.to_dict('records')
print("DataFrame converted to list of dictionaries:")
print(records)
print()

# Loop to access attributes
print("Loop 1: Using to_dict('records'):")
for i, record in enumerate(records):
    print(f"Row {i}:")
    print(f"  Name: {record['name']}")
    print(f"  Age: {record['age']}")
    print(f"  City: {record['city']}")
    print()

print("="*40)

# Method 2: Using iterrows() and converting each row to dictionary
print("Loop 2: Using iterrows() with to_dict():")
for index, row in df.iterrows():
    row_dict = row.to_dict()
    print(f"Row {index}:")
    print(f"  Name: {row_dict['name']}")
    print(f"  Age: {row_dict['age']}")
    print(f"  City: {row_dict['city']}")
    print()

print("="*40)

# Method 3: Direct iteration through records (most efficient)
print("Loop 3: Direct iteration through records:")
for record in df.to_dict('records'):
    print(f"Person: {record['name']}")
    print(f"Details: {record['age']} years old from {record['city']}")
    print()

print("="*40)

# Method 4: Using enumerate for row numbers
print("Loop 4: Using enumerate for row tracking:")
for row_num, person in enumerate(df.to_dict('records'), start=1):
    print(f"Person #{row_num}: {person['name']}")
    for key, value in person.items():
        print(f"  {key.capitalize()}: {value}")
    print()