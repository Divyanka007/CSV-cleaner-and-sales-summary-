---__MESSY CSV CLEANER AND SALES SUMMARY__--- 

_PROJECT DISCRIPTION_:
\nA Python command-line tool that reads messy orders from a csv file , checks and cleans the rows , then writes a clean csv file and concise summary report .

_KEY FEATURES_:
\n-- Reads messy orders from the give csv file , checks and cleans the rows.
\n-- Then rewrites the new clean csv file. 
\n-- Provides with a final concise sales summary.

_TOOLS USED_:
\n-- Python , basic NumPy , Pandas , CSV files , Matplotlib(for optional chart).

_BUILDING STEPS_:
\n1. Read the CSV and inspect its columns, types, missing values, and duplicates.
\n2. Clean whitespace and convert dates, quantities, and prices to consistent types.
\n3. Define and document what happens to duplicate IDs, missing required fields, invalid dates, and non-positive quantities.
   \nNever silently discard or fill questionable records.
\n4. Calculate each line total and export `orders_clean.csv`.
\n5. Create a small report with input/output row counts, issues found, total sales by category, and one chart if time allows.
__________________________________________________________________________________________________________________________________________________________________
