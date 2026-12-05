# Gurgaon Property Intelligence

An interactive dashboard for exploring asking prices, property sizes, locality
trends, listing status, RERA approval, and developer activity in the supplied
Gurgaon property dataset.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. The dashboard reads `cleaned_data.csv`
from this folder and falls back to `data.csv` if the cleaned file is absent.

## Dashboard features

- Filter listings by status, property type, locality, developer, RERA status,
  and BHK configuration.
- Compare median prices by locality and status, and median rates by BHK.
- Explore the size-to-price relationship with log-scaled axes.
- Review RERA comparisons, developer listing activity, and filtered records.
- Download the filtered listings as a CSV.

The analysis is descriptive and uses the project's supplied asking-price
listings; it is not live transaction data or investment advice.