"""
00_build_raw_data.py
----------------------
Transcribes Table 5.10 ("Youth population 15-35 years not in employment,
education or training (NEET) by region and type of locality") from the
Ghana Statistical Service's 2022 AHIES Quarter 3 Labour Statistics Report
into a structured CSV for analysis.

Source (official GSS publication):
https://statsghana.gov.gh/gssmain/fileUpload/pressrelease/AHIES%20QUARTER%20
3%202022%20LABOUR_STATISTICS_REPORT.pdf (Table 5.10, p.41-42)

This is a manual transcription of official published statistics (not raw
microdata scraping) — every figure below is directly readable in the source
PDF's table and can be cross-checked against it.
"""

import pandas as pd

# Each row: (quarter, region, locality, neet_count, youth_population)
# locality: 'Total', 'Urban', 'Rural'
rows = [
# ---------------- Q1 2022 ----------------
("Q1","Western","Total",154272,721326),("Q1","Western","Urban",94594,369682),("Q1","Western","Rural",59677,351645),
("Q1","Central","Total",216051,914303),("Q1","Central","Urban",145827,549889),("Q1","Central","Rural",70224,364414),
("Q1","Greater Accra","Total",601101,1905056),("Q1","Greater Accra","Urban",560477,1748349),("Q1","Greater Accra","Rural",40624,156707),
("Q1","Volta","Total",135663,513777),("Q1","Volta","Urban",68201,231813),("Q1","Volta","Rural",67462,281964),
("Q1","Eastern","Total",251699,975455),("Q1","Eastern","Urban",120647,495010),("Q1","Eastern","Rural",131052,480445),
("Q1","Ashanti","Total",518576,1860905),("Q1","Ashanti","Urban",319861,1166168),("Q1","Ashanti","Rural",198715,694737),
("Q1","Western North","Total",83454,320138),("Q1","Western North","Urban",28360,99501),("Q1","Western North","Rural",55094,220637),
("Q1","Ahafo","Total",45333,193375),("Q1","Ahafo","Urban",26393,94860),("Q1","Ahafo","Rural",18940,98514),
("Q1","Bono","Total",102045,413024),("Q1","Bono","Urban",70227,253293),("Q1","Bono","Rural",31818,159731),
("Q1","Bono East","Total",74278,413557),("Q1","Bono East","Urban",56147,227283),("Q1","Bono East","Rural",18131,186274),
("Q1","Oti","Total",41508,249146),("Q1","Oti","Urban",15615,83382),("Q1","Oti","Rural",25893,165764),
("Q1","Northern","Total",211474,805528),("Q1","Northern","Urban",94527,378756),("Q1","Northern","Rural",116947,426772),
("Q1","Savannah","Total",71884,215781),("Q1","Savannah","Urban",24145,69373),("Q1","Savannah","Rural",47739,146408),
("Q1","North East","Total",50713,223926),("Q1","North East","Urban",19264,78009),("Q1","North East","Rural",31449,145917),
("Q1","Upper East","Total",107963,460202),("Q1","Upper East","Urban",23655,114819),("Q1","Upper East","Rural",84308,345383),
("Q1","Upper West","Total",68579,297514),("Q1","Upper West","Urban",15603,78133),("Q1","Upper West","Rural",52976,219381),

# ---------------- Q2 2022 ----------------
("Q2","Western","Total",150461,736580),("Q2","Western","Urban",67428,379878),("Q2","Western","Rural",83033,356702),
("Q2","Central","Total",211463,921361),("Q2","Central","Urban",123592,551206),("Q2","Central","Rural",87871,370155),
("Q2","Greater Accra","Total",552871,1913426),("Q2","Greater Accra","Urban",501592,1756778),("Q2","Greater Accra","Rural",51279,156647),
("Q2","Volta","Total",130637,520419),("Q2","Volta","Urban",62072,235106),("Q2","Volta","Rural",68565,285313),
("Q2","Eastern","Total",253149,993063),("Q2","Eastern","Urban",114312,502210),("Q2","Eastern","Rural",138837,490853),
("Q2","Ashanti","Total",464763,1871869),("Q2","Ashanti","Urban",312277,1168133),("Q2","Ashanti","Rural",152486,703736),
("Q2","Western North","Total",64292,323747),("Q2","Western North","Urban",19103,100385),("Q2","Western North","Rural",45189,223362),
("Q2","Ahafo","Total",42456,197154),("Q2","Ahafo","Urban",22462,95894),("Q2","Ahafo","Rural",19994,101260),
("Q2","Bono","Total",93192,415825),("Q2","Bono","Urban",59382,254051),("Q2","Bono","Rural",33810,161774),
("Q2","Bono East","Total",68728,416697),("Q2","Bono East","Urban",39908,229229),("Q2","Bono East","Rural",28821,187468),
("Q2","Oti","Total",46860,252597),("Q2","Oti","Urban",16094,82111),("Q2","Oti","Rural",30766,170486),
("Q2","Northern","Total",194551,812720),("Q2","Northern","Urban",107183,379781),("Q2","Northern","Rural",87368,432939),
("Q2","Savannah","Total",59289,221992),("Q2","Savannah","Urban",20790,72268),("Q2","Savannah","Rural",38499,149723),
("Q2","North East","Total",58727,226129),("Q2","North East","Urban",20419,78951),("Q2","North East","Rural",38308,147178),
("Q2","Upper East","Total",107862,468120),("Q2","Upper East","Urban",25863,114584),("Q2","Upper East","Rural",81999,353537),
("Q2","Upper West","Total",64434,299269),("Q2","Upper West","Urban",10938,78081),("Q2","Upper West","Rural",53496,221188),

# ---------------- Q3 2022 ----------------
("Q3","Western","Total",156273,729095),("Q3","Western","Urban",74831,371248),("Q3","Western","Rural",81442,357847),
("Q3","Central","Total",208040,937227),("Q3","Central","Urban",126989,563038),("Q3","Central","Rural",81051,374188),
("Q3","Greater Accra","Total",555025,1890892),("Q3","Greater Accra","Urban",507983,1732039),("Q3","Greater Accra","Rural",47041,158854),
("Q3","Volta","Total",126412,532209),("Q3","Volta","Urban",65278,242168),("Q3","Volta","Rural",61134,290041),
("Q3","Eastern","Total",207879,988294),("Q3","Eastern","Urban",89868,493262),("Q3","Eastern","Rural",118012,495032),
("Q3","Ashanti","Total",468906,1865732),("Q3","Ashanti","Urban",285772,1167842),("Q3","Ashanti","Rural",183133,697890),
("Q3","Western North","Total",76829,326713),("Q3","Western North","Urban",23743,101345),("Q3","Western North","Rural",53086,225369),
("Q3","Ahafo","Total",41931,197290),("Q3","Ahafo","Urban",26462,97346),("Q3","Ahafo","Rural",15469,99944),
("Q3","Bono","Total",84114,414306),("Q3","Bono","Urban",54323,255181),("Q3","Bono","Rural",29791,159124),
("Q3","Bono East","Total",68956,418838),("Q3","Bono East","Urban",46906,232781),("Q3","Bono East","Rural",22050,186057),
("Q3","Oti","Total",46500,253998),("Q3","Oti","Urban",19328,83386),("Q3","Oti","Rural",27172,170613),
("Q3","Northern","Total",179487,818631),("Q3","Northern","Urban",98082,383260),("Q3","Northern","Rural",81404,435371),
("Q3","Savannah","Total",62618,225479),("Q3","Savannah","Urban",18087,70718),("Q3","Savannah","Rural",44532,154760),
("Q3","North East","Total",55931,230506),("Q3","North East","Urban",20174,79105),("Q3","North East","Rural",35757,151401),
("Q3","Upper East","Total",114214,471742),("Q3","Upper East","Urban",19444,116504),("Q3","Upper East","Rural",94771,355238),
("Q3","Upper West","Total",65311,309212),("Q3","Upper West","Urban",13762,80750),("Q3","Upper West","Rural",51549,228462),
]

df = pd.DataFrame(rows, columns=["quarter", "region", "locality", "neet_count", "youth_population"])
df["neet_rate_pct"] = (df["neet_count"] / df["youth_population"] * 100).round(1)

# Sanity check against the report's own stated national totals for Q1 Total-Total row
# (2,734,592 NEET / 10,483,012 youth = 26.1%) — verified by summing regional Total rows.
national_check = df[df["locality"] == "Total"].groupby("quarter")[["neet_count", "youth_population"]].sum()
national_check["rate"] = (national_check["neet_count"] / national_check["youth_population"] * 100).round(1)
print("National totals reconstructed from regional data (sanity check vs. report):")
print(national_check)

df.to_csv("../data/ghana_youth_neet_by_region.csv", index=False)
print(f"\nSaved {len(df)} rows to ../data/ghana_youth_neet_by_region.csv")
