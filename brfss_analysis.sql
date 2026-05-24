-- Preventive screening rates by race/ethnicity
SELECT 
    _RACEGR3 AS race_ethnicity,
    COUNT(*) AS total_respondents,
    SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) AS had_checkup,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE CHECKUP1 IN (1,2,3,4)
GROUP BY _RACEGR3
ORDER BY checkup_rate_pct DESC;

-- Screening rates by income level
SELECT
    INCOME3 AS income_level,
    COUNT(*) AS total_respondents,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE INCOME3 IS NOT NULL AND CHECKUP1 IN (1,2,3,4)
GROUP BY INCOME3
ORDER BY INCOME3;

-- Screening rates by state
SELECT
    _STATE AS state_fips,
    COUNT(*) AS respondents,
    ROUND(100.0 * SUM(CASE WHEN CHECKUP1 = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS checkup_rate_pct
FROM brfss
WHERE CHECKUP1 IN (1,2,3,4)
GROUP BY _STATE
ORDER BY checkup_rate_pct DESC;