## How to Run

1. Open terminal in this folder
2. To Run Python file

python3 process_data.py

## What the Script Does

1. Loads "sample_data.csv"
2. Drops rows with missing key_column
3. Converts date_column to datetime
4. Handles invalid values in value_column and value (replaces with 0)
5. Creates new_column = value_column × 2
6. Groups by category and calculates sum, mean, count of value

## Output

When you run the script, you will see this in the terminal

         value
         sum    mean count
category
A       542.3  20.09    27
B       521.8  19.33    27
C       538.1  19.93    27
D       518.4  19.20    27
E       531.2  19.67    27
F       508.7  18.84    27

Processed 149 valid rows.

