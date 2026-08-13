# Ghana Youth NEET Analysis: Regional Patterns in Youth Labour Market Exclusion

**A national-development data analysis project — Python, pandas, matplotlib — using official Ghana Statistical Service data to identify where youth are most excluded from employment, education, and training.**

## Business/policy context

Ghana has a young, fast-growing population (median age 21.1 years, ~37% under 15), and youth unemployment is one of the country's most persistent development challenges. **NEET (Not in Employment, Education, or Training)** is a broader and arguably more useful measure than the unemployment rate alone, because it also captures young people who have stopped looking for work or never entered the education/training system at all — not just those actively job-seeking.

This project analyzes **official Ghana Statistical Service (GSS) data** to answer: *which regions of Ghana have the most severe youth NEET problem, is it an urban or rural issue, and is the situation improving?*

**Dataset:** Table 5.10 from the GSS's [2022 AHIES Quarter 3 Labour Statistics Report](https://statsghana.gov.gh/gssmain/fileUpload/pressrelease/AHIES%20QUARTER%203%202022%20LABOUR_STATISTICS_REPORT.pdf) — youth (15–35 years) NEET counts and rates for all 16 regions of Ghana, broken down by urban/rural locality, across the first three quarters of 2022. This is the most granular officially published regional NEET breakdown available.

## A note on data provenance

The GSS publishes this data as formatted PDF tables rather than a downloadable CSV. The dataset in this repo (`data/ghana_youth_neet_by_region.csv`) was **manually transcribed** from Table 5.10 of the official PDF (page 41–42) — every figure can be verified against the source document linked above. As a data-quality check, I reconstructed the national NEET rate by summing all 16 regions' figures and compared it against the report's own stated national totals (26.1% / 24.2% / 23.7% for Q1/Q2/Q3) — the reconstruction matched to within a single person, confirming an accurate transcription.

## Business/research questions answered

1. Which regions have the highest and lowest youth NEET rates?
2. Is youth NEET primarily an urban or rural problem nationally — and does that hold true in every region?
3. Did the national NEET rate improve or worsen across 2022?
4. Which regions improved the most, and which got worse, over the same period?
5. In absolute terms, where are the largest numbers of NEET youth concentrated?

## Process

1. **Transcribe & validate** (`notebooks/00_build_raw_data.py`) — manually transcribed the official GSS table into a structured CSV, then validated it by cross-checking reconstructed national totals against the report's own published figures.
2. **Analyze** (`notebooks/01_analysis.py`) — computed regional rankings, urban/rural splits, quarter-over-quarter change, and identified regions with atypical patterns (e.g., urban NEET exceeding rural).
3. **Visualize** (`notebooks/02_build_dashboard.py`) — built a 4-panel dashboard covering regional ranking, the national urban/rural trend, quarter-over-quarter change by region, and absolute youth numbers in the worst-affected regions.

## Key findings

- **Greater Accra has the highest average youth NEET rate (30.0%)** of any region — a counterintuitive result, since it's Ghana's wealthiest and most urbanized region. This suggests the country's most competitive labour market is also where the most youth are stuck outside it, likely reflecting high job-seeker competition and in-migration of youth seeking (but not yet finding) opportunity.
- **Nationally, youth NEET is a slightly bigger urban problem than rural** (24.6% urban vs. 22.6% rural in Q3 2022) — this cuts against a common assumption that rural areas are the primary concern, though the pattern reverses in several individual regions (e.g., Northern, Ahafo, Bono East all show urban NEET well above rural).
- **The national NEET rate improved over 2022**, falling from 26.1% (Q1) to 23.7% (Q3) — a 2.4 percentage-point improvement in nine months, representing roughly 216,000 fewer NEET youth.
- **Savannah, Eastern, and Northern regions improved the most** (−5.5, −4.8, −4.4 percentage points respectively), while **North East and Oti regions moved in the wrong direction** (+1.7 and +1.6 points) — worth flagging for targeted follow-up.
- **In absolute numbers, Greater Accra (555,000) and Ashanti (469,000) NEET youth dwarf every other region** — together accounting for over 40% of all NEET youth nationally, simply due to population size. Any national NEET-reduction policy that ignores these two regions would miss most of the affected population.

## Recommendations

- Investigate *why* Greater Accra's NEET rate is highest despite being the most economically developed region — likely candidates include saturated entry-level job markets and high youth in-migration; this needs qualitative follow-up beyond what this dataset can show.
- Target interventions by absolute numbers, not just by rate — Greater Accra and Ashanti alone account for the largest share of affected youth in raw terms.
- Study what Savannah, Eastern, and Northern did right in 2022 that led to the sharpest improvements, as those approaches may be replicable elsewhere.
- Flag North East and Oti for closer monitoring given their worsening trend, even though their absolute NEET numbers are comparatively small.

## Repo structure

```
data/           transcribed and validated GSS NEET dataset (CSV)
notebooks/      data transcription/validation, analysis, and dashboard scripts
outputs/        dashboard.png
```

## Tools used

Python (pandas, matplotlib), data transcription and validation, regional/temporal comparative analysis.

---
*Data source: Ghana Statistical Service, Annual Household Income and Expenditure Survey (AHIES), Quarter 3 2022 Labour Statistics Report. This project uses official published statistics for analytical and portfolio purposes; it is not affiliated with or endorsed by the Ghana Statistical Service.*
