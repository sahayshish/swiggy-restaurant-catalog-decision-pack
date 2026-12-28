# Swiggy Restaurant Catalog Decision Pack

## Project Overview

This project uses business analytics and agentic AI to
identify restaurant catalog investment priorities across
eight Tier-1 Indian cities.

The analysis uses synthetic data and does not represent
actual Swiggy restaurant records or business performance.

## Business Objectives

1. Clean and validate the restaurant listing dataset.
2. Identify cuisines and price tiers driving order volume.
3. Test business hypotheses using statistical methods.
4. Rank cuisines using a weighted investment scoring model.
5. Evaluate ranking stability through sensitivity analysis.
6. Develop and verify an AI-assisted insight assistant.

## Technologies Used

- Python
- Pandas
- NumPy
- SciPy
- Google Colab
- Google Gemini

## Execution Instructions

Run all commands from the repository root directory.

```bash
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The raw dataset is generated automatically and is not
included in the repository.

## Dataset Fingerprint

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Data-Cleaning Rules and Rationale

1. Remove exact duplicate rows to avoid inflated restaurant
   counts and order volumes.

2. Count data-quality defects after removing duplicates
   and before correcting values to establish an accurate
   baseline for the data-quality audit.

3. Standardise city names, cuisine names and chain status
   to ensure consistent grouping and categorisation.

4. Replace impossible numerical values with the respective
   valid-value medians, which are resistant to extreme values.
   All three medians are calculated before replacement
   using the de-duplicated all-city dataset.

5. Fill missing ratings using the mean of non-blank ratings,
   calculated after correcting impossible ratings but before
   filling blanks, to retain useful restaurant records.

6. Filter the dataset to the eight Tier-1 cities after cleaning
   to align the analysis with the specified business scope.

7. Create price tiers using cleaned prices to enable consistent
   comparisons across restaurant price segments.

## Project Structure

- generate_data.py: Provided synthetic data generator.
- helpers.py: Provided analytical helper functions.
- code/: Python scripts for Parts A, B and C.
- outputs/: Calculated results and CSV tables.
- docs/: KPI tree, data dictionary, business findings,
  chart specification and executive memo.
- agent/: Agent specification, grounding pack,
  baseline run, guided run and verification log.

## Key Findings

- North Indian generates the highest total monthly orders.
- Biryani generates the highest average orders per restaurant.
- Mid-tier restaurants lead in average monthly orders.
- Biryani, South Indian and Mughlai rank highest under
  the base investment scoring model.
- Biryani is the only cuisine stable across all four
  weighting scenarios.

## AI Assistance Disclosure

ChatGPT was used to assist with Python code development,
explanations, debugging and drafting project documentation.

Google Gemini was used for the baseline and guided AI
experiments. The AI responses were recorded and verified
against the calculated project results.

The project calculations were executed and checked in
Google Colab. Final accountability for the analysis and
submitted work remains with the author.
