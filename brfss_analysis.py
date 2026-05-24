import sqlite3
import pandas as pd

conn = sqlite3.connect('/Users/bray-yonmoss/Downloads/brfss.db')

# Query 1 - Race/Ethnicity
race = pd.read_sql_query("""
SELECT 
    _RACEGR3 AS race_ethnicity,
    COUNT(*) AS total_respondents,
    SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) AS had_checkup,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE CHECKUP1 IN (1,2,3,4)
GROUP BY _RACEGR3
ORDER BY checkup_rate_pct DESC
""", conn)
race.to_csv('/Users/bray-yonmoss/Downloads/race_checkup.csv', index=False)
print("Race query done!")

# Query 2 - Income
income = pd.read_sql_query("""
SELECT
    INCOME3 AS income_level,
    COUNT(*) AS total_respondents,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE INCOME3 IS NOT NULL AND CHECKUP1 IN (1,2,3,4)
GROUP BY INCOME3
ORDER BY INCOME3
""", conn)
income.to_csv('/Users/bray-yonmoss/Downloads/income_checkup.csv', index=False)
print("Income query done!")

# Query 3 - State
state = pd.read_sql_query("""
SELECT
    _STATE AS state_fips,
    COUNT(*) AS respondents,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE CHECKUP1 IN (1,2,3,4)
GROUP BY _STATE
ORDER BY checkup_rate_pct DESC
""", conn)
state.to_csv('/Users/bray-yonmoss/Downloads/state_checkup.csv', index=False)
print("State query done!")

conn.close()
print("All CSV files saved to Downloads!")
