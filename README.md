# Fossil App Data Analysis

Analysis project for comparing two interface styles in a fossil-identification app: a chat-based interface and a form-based interface. The repository contains the raw session export, a small cleaning script, and a Jupyter notebook that produces the quantitative and qualitative analysis.

## What This Project Does

This project analyzes participant study data collected from research sessions. The main notebook focuses on:

- participant characteristics such as age group, tech savviness, and fossil expertise
- overall evaluation of the chat and form interfaces across six rating items
- overall interface preference and how preference aligns with average ratings
- order effects based on which interface participants used first
- relationships between preference and age, tech savviness, and fossil expertise
- task-completion time differences between interfaces
- match or mismatch between stated preference and actual performance
- qualitative reasons participants gave for preferring chat or form
- mixed-method interpretation that links qualitative themes back to quantitative patterns

## Repository Contents

- `analysis.ipynb` — main analysis notebook
- `clean_csv.py` — removes metadata columns and writes a cleaned CSV for analysis
- `research_sessions_data.csv` — raw exported study data
- `research_sessions_data_cleaned.csv` — cleaned dataset used by the notebook
- `requirements.txt` — Python dependencies

## Data Flow

1. Start with `research_sessions_data.csv`.
2. Run `clean_csv.py` to remove fields that are not needed for the analysis output.
3. Open `analysis.ipynb`.
4. Run the notebook against `research_sessions_data_cleaned.csv`.

The notebook currently reads the cleaned CSV directly from the project root.

## Dataset Overview

The raw dataset includes participant characteristics, interface order, task completion times, per-task rating items, overall preference, and an open-text preference reason.

Examples of fields in the raw export:

- participant background: `age_group`, `tech_savviness`, `fossil_expertise`
- study flow: `first_interface`, `task1_interface`, `task2_interface`
- performance: `task1_time_seconds`, `task2_time_seconds`, `task2_interaction_count`
- ratings: `task1_q1` through `task1_q6`, `task2_q1` through `task2_q6`
- outcome variables: `preference`, `preference_reason`, `first_fossil`

The cleaning step removes metadata and personally identifying fields such as IDs, timestamps, language, email, and a few bookkeeping columns.

## Setup

Create and activate a virtual environment, then install dependencies.

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

### 1. Generate the cleaned dataset

```powershell
python clean_csv.py
```

By default, this reads `research_sessions_data.csv` and writes `research_sessions_data_cleaned.csv`.

You can also provide custom input and output paths:

```powershell
python clean_csv.py path\to\input.csv path\to\output.csv
```

### 2. Run the notebook

Start Jupyter and open the notebook:

```powershell
jupyter notebook
```

Then open `analysis.ipynb` and run the cells in order.

## Notebook Structure

The notebook is organized into sections that mirror a research-results chapter:

- `4.1 Participant characteristics`
- `4.2 Overall evaluation of both interfaces`
- `4.3 Overall interface preference`
- `4.4 Factors related to interface preference`
- `4.5 Preference versus task performance`
- `4.6 Qualitative reasons for interface preference`

This makes it suitable both for exploratory work and for producing tables and figures that can be reused in a report or thesis chapter.

## Cleaning Script Behavior

`clean_csv.py` performs a minimal transformation so the analysis notebook can work from a cleaner file:

- removes unused metadata columns
- keeps the survey and performance columns needed for analysis
- preserves CSV headers and row order
- reorders `task1_q6` after `task1_q5`
- reorders `task2_q6` after `task2_q5`

The script does not perform statistical preprocessing, recoding, or imputation. Those steps are handled inside the notebook where needed.

## Dependencies

Main libraries used in the project:

- Jupyter for notebook execution
- pandas and NumPy for data handling
- matplotlib and seaborn for plots
- SciPy for statistical tests

The full dependency list is in `requirements.txt`.

## Reproducibility Notes

- Keep the CSV files in the project root unless you also update the path in the notebook.
- Run notebook cells in order to ensure derived tables and helper variables exist when later sections use them.
- Some later sections reuse variables created earlier in the notebook, so partial execution can produce missing-variable errors.

## Possible Next Improvements

- export notebook figures automatically to a `figures/` directory
- move repeated helper functions out of the notebook into a reusable Python module
- add a data dictionary for all survey and task fields
- pin exact package versions for stricter reproducibility
