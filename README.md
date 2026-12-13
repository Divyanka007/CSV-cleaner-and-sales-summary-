---__MESSY CSV CLEANER AND SALES SUMMARY__--- 

_PROJECT DISCRIPTION_:
A Python command-line tool that reads messy orders from a csv file , checks and cleans the rows , then writes a clean csv file and concise summary report .

_KEY FEATURES_:
-- Reads messy orders from the give csv file , checks and cleans the rows.
-- Then rewrites the new clean csv file. 
-- Provides with a final concise sales summary.

_TOOLS USED_:
-- Python , basic NumPy , Pandas , CSV files , Matplotlib(for optional chart).

_BUILDING STEPS_:
1. Read the CSV and inspect its columns, types, missing values, and duplicates.
2. Clean whitespace and convert dates, quantities, and prices to consistent types.
3. Define and document what happens to duplicate IDs, missing required fields, invalid dates, and non-positive quantities.
   Never silently discard or fill questionable records.
4. Calculate each line total and export `orders_clean.csv`.
5. Create a small report with input/output row counts, issues found, total sales by category, and one chart if time allows.
__________________________________________________________________________________________________________________________________________________________________
