import streamlit as st
import pandas as pd
from earthquake import engine
st.title("🌍Earthquake Data Analysis Dashboard")

st.subheader("USGS Earthquake Data Analysis")
st.write(
    "Select any problem statement (1–30) to run the corresponding SQL query."
)

# --------------------------------------------------
# 30 SQL QUERIES
# --------------------------------------------------

queries = {

"1. Top 10 Strongest Earthquakes": """
SELECT
    place,
    country,
    mag,
    depth_km,
    time
FROM earthquake_data
ORDER BY mag DESC
LIMIT 10;
""",

"2. Top 10 Deepest Earthquakes": """
SELECT
    place,
    country,
    depth_km,
    mag
FROM earthquake_data
ORDER BY depth_km DESC
LIMIT 10;
""",

"3. Shallow Earthquakes (<50 km) with Magnitude >7.5": """
SELECT
    place,
    country,
    depth_km,
    mag
FROM earthquake_data
WHERE depth_km <50
AND mag > 7.5
ORDER BY mag DESC;
""",

"4. Average Depth per Country": """
SELECT
    country,
    ROUND(AVG(depth_km)::NUMERIC,2) AS average_depth
FROM earthquake_data
GROUP BY country
ORDER BY average_depth DESC;
""",

"5. Average Magnitude per Magnitude Type": """
SELECT
    mag_type,
    ROUND(AVG(mag)::NUMERIC, 2) AS average_magnitude
FROM earthquake_data
GROUP BY mag_type
ORDER BY average_magnitude DESC;
""",

"6. Year with Most Earthquakes": """
SELECT
    year,
    COUNT (*) as total_earthquakes
FROM earthquake_data
GROUP BY year
ORDER BY total_earthquakes DESC;
""",

"7. Month with Highest Number of Earthquakes": """
SELECT
    month,
    COUNT (*) as total_earthquakes
FROM earthquake_data
GROUP BY month
ORDER BY total_earthquakes DESC;
""",

"8. Day of Week with Most Earthquakes": """
SELECT
    day_of_week,
    COUNT (*) as total_earthquakes
FROM earthquake_data
GROUP BY day_of_week
ORDER BY total_earthquakes DESC;
""",

"9. Count of Earthquakes per Hour": """
SELECT
    hour,
    COUNT (*) as total_earthquakes
FROM earthquake_data
GROUP BY hour
ORDER BY hour;
""",

"10. Most Active Reporting Network": """
SELECT
    net,
    COUNT(*) AS total_reports
FROM earthquake_data
GROUP BY net
ORDER BY total_reports DESC;
""",

"11. Top 5 Places with Highest Casualties": """
SELECT
    place,
    country,
    mag,
    sig
FROM earthquake_data
ORDER BY sig DESC
LIMIT 5;
""",

"12. Total Estimated Economic Loss per Continent":
None,

"13. Average Economic Loss by Alert Level": """
SELECT
    alert,
    ROUND(AVG(mag)::NUMERIC,2) AS average_magnitude
FROM earthquake_data
GROUP BY alert
ORDER BY average_magnitude DESC;
""",

"14. Count of Reviewed vs Automatic Earthquakes": """
SELECT
    status,
    COUNT(*) AS total
FROM earthquake_data
GROUP BY status;
""",

"15. Count by Earthquake Type": """
SELECT
    type,
    COUNT(*) AS total
FROM earthquake_data
GROUP BY type
ORDER BY total DESC;
""",

"16. Number of Earthquakes by Data Type": """
SELECT
    types,
    COUNT(*) AS total
FROM earthquake_data
GROUP BY types
ORDER BY total DESC;
""",

"17. Average RMS and GAP by Country":
None,

"18. Events with High Station Coverage": """
SELECT
    place,
    country,
    nst,
    mag
FROM earthquake_data
WHERE nst > 50
ORDER BY nst DESC;
""",

"19. Number of Tsunami Events per Year": """
SELECT
    year,
    COUNT(*) AS tsunami_events
FROM earthquake_data
WHERE tsunami=1
GROUP BY year
ORDER BY tsunami_events;
""",

"20. Count Earthquakes by Alert Level": """
SELECT
    alert,
    COUNT(*) AS total
FROM earthquake_data
GROUP BY alert
ORDER BY total DESC;
""",

"21. Top 5 Countries with Highest Average Magnitude (Past 5 Years)": """
SELECT
    country,
    ROUND(AVG(mag)::NUMERIC,2) AS average_magnitude
FROM earthquake_data
WHERE year >= EXTRACT(YEAR FROM CURRENT_DATE) - 5
GROUP BY country
ORDER BY average_magnitude DESC
LIMIT 5;
""",

"22. Countries with Both Shallow and Deep Earthquakes in the Same Month": """
SELECT
    country,
    year,
    month
FROM earthquake_data
GROUP BY country, year, month
HAVING
COUNT(CASE WHEN depth_category='Shallow' THEN 1 END )>0
AND
COUNT(CASE WHEN depth_category='Deep' THEN 1 END)>0;
""",

"23. Year-over-Year Growth Rate of Earthquakes": """
WITH yearly AS (
    SELECT
        year,
        COUNT(*) AS total
    FROM earthquake_data
    GROUP BY year
)
SELECT
    year,
    total,
    LAG(total) OVER (ORDER BY year) AS previous_year,
    ROUND(
        ((total - LAG(total) OVER (ORDER BY year)) * 100.0) /
        LAG(total) OVER (ORDER BY year),
        2
    ) AS growth_percent
FROM yearly
ORDER BY year;
""",

"24. Top 3 Most Seismically Active Countries": """
SELECT
    country,
    COUNT(*) AS frequency,
    ROUND(AVG(mag)::NUMERIC,2) AS average_magnitude
FROM earthquake_data
GROUP BY country
ORDER BY frequency DESC,
average_magnitude DESC
LIMIT 3;
""",

"25. Average Depth Near the Equator (±5°)": """
SELECT
    country,
    ROUND(AVG(depth_km)::NUMERIC, 2) AS average_depth
FROM earthquake_data
WHERE latitude BETWEEN -5 and 5
GROUP BY country
ORDER BY average_depth DESC;
""",

"26. Ratio of Shallow to Deep Earthquakes": """
SELECT
    country,
    SUM(CASE WHEN depth_category='Shallow' THEN 1 ELSE 0 END) AS shallow,
    SUM(CASE WHEN depth_category='Deep' THEN 1 ELSE 0 END) AS deep,
    ROUND(
        SUM(CASE WHEN depth_category='Shallow' THEN 1 ELSE 0 END)::NUMERIC/
        NULLIF(
            SUM(CASE WHEN depth_category='Deep' THEN 1 ELSE 0 END),
            0
        ),
        2
    ) AS shallow_deep_ratio
FROM earthquake_data
GROUP BY country
ORDER BY shallow_deep_ratio DESC NULLS LAST;
""",

"27. Average Magnitude: Tsunami vs No Tsunami": """
SELECT
    tsunami,
    ROUND(AVG(mag)::NUMERIC, 2) AS average_magnitude
FROM earthquake_data
GROUP BY tsunami;
""",

"28. Events with Lowest Data Reliability": """
SELECT
    place,
    country,
    gap,
    rms,
    mag
FROM earthquake_data
ORDER BY gap DESC,
rms DESC
LIMIT 20;
""",

"29. Consecutive Earthquakes Within 1 Hour":
None,

"30. Regions with Highest Frequency of Deep-Focus Earthquakes": """
SELECT
    country,
    COUNT(*) AS deep_focus_events
FROM earthquake_data
WHERE depth_km > 300
GROUP BY country
ORDER BY deep_focus_events DESC;
"""

}

# --------------------------------------------------
# SELECT PROBLEM STATEMENT
# --------------------------------------------------

st.markdown(
    '<div class="section">Choose Problem Statement</div>',
    unsafe_allow_html=True
)

selected_problem = st.selectbox(
    "Choose Task Number",
    list(queries.keys()),
    label_visibility="collapsed"
)

# --------------------------------------------------
# RUN QUERY
# --------------------------------------------------

if st.button("Run Query"):

    query = queries[selected_problem]

    # For unavailable questions
    if query is None:

        st.warning(
            "SQL logic is not available for this problem statement "
            "based on the provided data."
        )

    else:

        try:

            df = pd.read_sql(query, engine)

            st.markdown(
                f'<div class="result">Results for: {selected_problem}</div>',
                unsafe_allow_html=True
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            # Download result
            csv = df.to_csv(index=False)

            st.download_button(
                "Download Results",
                csv,
                "earthquake_results.csv",
                "text/csv"
            )

        except Exception as e:

            st.error("Error executing SQL query.")

            st.code(str(e))

# --------------------------------------------------
# FOOTER
# --------------------------------------------------