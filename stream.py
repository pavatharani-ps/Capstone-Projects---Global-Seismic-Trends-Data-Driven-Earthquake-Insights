import streamlit as st
import pymysql
import pandas as pd

# ===============================
# PAGE CONFIG
# ===============================
st.set_page_config(page_title="Earthquake Insights", layout="wide")

st.title("🌍 Earthquake Insights Dashboard")


# ===============================
# DATABASE CONNECTION
# ===============================
def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="db12345",
        database="earthquake_insights",
    )


# ===============================
# GET COLUMN NAMES
# ===============================
def get_columns():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SHOW COLUMNS FROM earthquakes")
    columns = [row[0] for row in cursor.fetchall()]
    conn.close()

    # Remove id and description from list (since we always show them)
    columns.remove("id")
    columns.remove("description")

    return columns


# ===============================
# RUN QUERY
# ===============================
def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df


# ======================================
# MAGNITUDE & DEPTH SECTION
# ======================================


question = st.selectbox(
    "Select Question",
    [
        "Select Question",
        # Magnitude & Depth
        "Query 1: Top 10 Strongest Earthquakes",
        "Query 2: Top 10 Deepest Earthquakes",
        "Query 3: Shallow (<50km) & Mag > 7.5",
        "Query 4: Average Depth Per Continent",
        "Query 5: Average Magnitude Per magType",
        # Time Analysis
        "Query 6: Year with Most Earthquakes",
        "Query 7: Month with Highest Earthquakes",
        "Query 8: Day of Week with Most Earthquakes",
        "Query 9: Earthquake Count Per Hour",
        "Query 10: Most Active Reporting Network",
        # Casualties & Economic Loss
        "Query 11: Top 5 Places with Highest Casualties",
        "Query 12: Total Economic Loss Per Continent",
        "Query 13: Average Economic Loss by Alert Level",
        # Event Type & Quality Metrics
        "Query 14: Reviewed vs Automatic Earthquakes",
        "Query 15: Count by Earthquake Type",
        "Query 16: Number of Earthquakes by Data Types",
        "Query 17: Average RMS and Gap per Continent",
        "Query 18: High Station Coverage Events (nst > 100)",
        # Tsunamis & Alerts
        "Query 19: Number of tsunamis triggered per year",
        "Query 20: Count earthquakes by alert levels",
        # Seismic Pattern & Trends Analysis
        "Query 21: Top 5 Countries by Avg Magnitude (Last 10 Years)",
        # "Query 22: Countries with Shallow & Deep Quakes Same Month",
        "Query 22: Global Year-over-Year Growth",
        "Query 23: Top 3 Most Seismically Active Regions",
        # Depth, Location & Distance-Based  Analysis
        "Query 24: Avg Depth Near Equator (±5°)",
        "Query 25: Highest Shallow to Deep Ratio by Country",
        "Query 26: Avg Magnitude Difference (Tsunami vs No Tsunami)",
        "Query 27: Lowest Data Reliability Events (Gap & RMS)",
        "Query 28: Regions with Most Deep-Focus Earthquakes",
    ],
)

if question == "Query 1: Top 10 Strongest Earthquakes":

    query = """
    SELECT id, description, mag, depth_km, place
    FROM earthquakes
    ORDER BY mag DESC
    LIMIT 10;
    """

elif question == "Query 2: Top 10 Deepest Earthquakes":

    query = """
    SELECT id, description, depth_km, mag, place
    FROM earthquakes
    ORDER BY depth_km DESC
    LIMIT 10;
    """

elif question == "Query 3: Shallow (<50km) & Mag > 7.5":

    query = """
    SELECT id, description, mag, depth_km, place
    FROM earthquakes
    WHERE depth_km < 50 AND mag > 7.5
    ORDER BY mag DESC;
    """

elif question == "Query 4: Average Depth Per Continent":

    query = """
    SELECT
        CASE
            WHEN latitude BETWEEN -60 AND 15 AND longitude BETWEEN -90 AND -30 THEN 'South America'
            WHEN latitude BETWEEN 15 AND 70 AND longitude BETWEEN -170 AND -50 THEN 'North America'
            WHEN latitude BETWEEN -40 AND 10 AND longitude BETWEEN 110 AND 180 THEN 'Australia'
            WHEN latitude BETWEEN 35 AND 70 AND longitude BETWEEN -10 AND 40 THEN 'Europe'
            WHEN latitude BETWEEN -35 AND 35 AND longitude BETWEEN -20 AND 50 THEN 'Africa'
            ELSE 'Asia/Other'
        END AS continent,
        AVG(depth_km) AS avg_depth
    FROM earthquakes
    GROUP BY continent;
    """

elif question == "Query 5: Average Magnitude Per magType":

    query = """
    SELECT magType, AVG(mag) AS avg_magnitude
    FROM earthquakes
    GROUP BY magType
    ORDER BY avg_magnitude DESC;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)

# ======================================
# TIME ANALYSIS SECTION
# ======================================

if question == "Query 6: Year with Most Earthquakes":

    query = """
    SELECT YEAR(time) AS year, COUNT(*) AS total_earthquakes
    FROM earthquakes
    GROUP BY YEAR(time)
    ORDER BY total_earthquakes DESC
    LIMIT 1;
    """

elif question == "Query 7: Month with Highest Earthquakes":

    query = """
    SELECT 
    MONTH(time) AS month_number,
    MONTHNAME(time) AS month_name,
    COUNT(*) AS total_earthquakes
    FROM earthquakes
    GROUP BY MONTH(time), MONTHNAME(time)
    ORDER BY total_earthquakes DESC
    LIMIT 1;
    """

elif question == "Query 8: Day of Week with Most Earthquakes":

    query = """
    SELECT DAYNAME(time) AS day_of_week, COUNT(*) AS total_earthquakes
    FROM earthquakes
    GROUP BY DAYNAME(time)
    ORDER BY total_earthquakes DESC
    LIMIT 1;
    """

elif question == "Query 9: Earthquake Count Per Hour":

    query = """
    SELECT HOUR(time) AS hour_of_day, COUNT(*) AS total_earthquakes
    FROM earthquakes
    GROUP BY HOUR(time)
    ORDER BY hour_of_day;
    """

elif question == "Query 10: Most Active Reporting Network":

    query = """
    SELECT net, COUNT(*) AS total_reports
    FROM earthquakes
    GROUP BY net
    ORDER BY total_reports DESC
    LIMIT 1;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)

# ======================================
# CASUALITIES & ECONOMIC LOSS
# ======================================

if question == "Query 11: Top 5 Places with Highest Casualties":

    query = """
    SELECT place, SUM(casualties) AS total_casualties
    FROM earthquakes
    GROUP BY place
    ORDER BY total_casualties DESC
    LIMIT 5;
    """

elif question == "Query 12: Total Economic Loss Per Continent":

    query = """
    SELECT
        CASE
            WHEN latitude BETWEEN -60 AND 15 AND longitude BETWEEN -90 AND -30 THEN 'South America'
            WHEN latitude BETWEEN 15 AND 70 AND longitude BETWEEN -170 AND -50 THEN 'North America'
            WHEN latitude BETWEEN -40 AND 10 AND longitude BETWEEN 110 AND 180 THEN 'Australia'
            WHEN latitude BETWEEN 35 AND 70 AND longitude BETWEEN -10 AND 40 THEN 'Europe'
            WHEN latitude BETWEEN -35 AND 35 AND longitude BETWEEN -20 AND 50 THEN 'Africa'
            ELSE 'Asia/Other'
        END AS continent,
        SUM(economic_loss) AS total_loss
    FROM earthquakes
    GROUP BY continent;
    """

elif question == "Query 13: Average Economic Loss by Alert Level":

    query = """
    SELECT alert, AVG(economic_loss) AS avg_loss
    FROM earthquakes
    GROUP BY alert;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)


# ======================================
# EVENT TYPE & QUALITY METRICS
# ======================================

if question == "Query 14: Reviewed vs Automatic Earthquakes":

    query = """
    SELECT status, COUNT(*) AS total
    FROM earthquakes
    GROUP BY status;
    """

elif question == "Query 15: Count by Earthquake Type":

    query = """
    SELECT eventType, COUNT(*) AS total
    FROM earthquakes
    GROUP BY eventType;
    """

elif question == "Query 16: Number of Earthquakes by Data Types":

    query = """
    SELECT types, COUNT(*) AS total
    FROM earthquakes
    GROUP BY types
    ORDER BY total DESC;
    """

elif question == "Query 17: Average RMS and Gap per Continent":

    query = """
    SELECT
        CASE
            WHEN latitude BETWEEN -60 AND 15 AND longitude BETWEEN -90 AND -30 THEN 'South America'
            WHEN latitude BETWEEN 15 AND 70 AND longitude BETWEEN -170 AND -50 THEN 'North America'
            WHEN latitude BETWEEN -40 AND 10 AND longitude BETWEEN 110 AND 180 THEN 'Australia'
            WHEN latitude BETWEEN 35 AND 70 AND longitude BETWEEN -10 AND 40 THEN 'Europe'
            WHEN latitude BETWEEN -35 AND 35 AND longitude BETWEEN -20 AND 50 THEN 'Africa'
            ELSE 'Asia/Other'
        END AS continent,
        AVG(rms) AS avg_rms,
        AVG(gap) AS avg_gap
    FROM earthquakes
    GROUP BY continent;
    """

elif question == "Query 18: High Station Coverage Events (nst > 100)":

    query = """
    SELECT id, description, nst, mag, place
    FROM earthquakes
    WHERE nst > 100
    ORDER BY nst DESC;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)


# ======================================
# TSUNAMIS & ALERTS
# ======================================

if question == "Query 19: Number of tsunamis triggered per year":

    query = """
    SELECT YEAR(time) AS year,
            COUNT(*) AS tsunami_count
    FROM earthquakes
    WHERE tsunami = 1
    GROUP BY YEAR(time)
    ORDER BY year;
    """

elif question == "Query 20: Count earthquakes by alert levels":

    query = """
    SELECT alert,
            COUNT(*) AS total
    FROM earthquakes
    GROUP BY alert
    ORDER BY total DESC;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)

# ======================================
# SEISMIC PATTERN & TRENDS ANALYSIS
# ======================================

if question == "Query 21: Top 5 Countries by Avg Magnitude (Last 10 Years)":

    query = """
    SELECT 
        TRIM(SUBSTRING_INDEX(place, ',', -1)) AS country,
        AVG(mag) AS avg_magnitude
    FROM earthquakes
    WHERE time >= DATE_SUB(CURDATE(), INTERVAL 10 YEAR)
    GROUP BY country
    ORDER BY avg_magnitude DESC
    LIMIT 5;
    """

# elif question == "Query 22: Countries with Shallow & Deep Quakes Same Month":

#     query = """
#     SELECT
#         TRIM(SUBSTRING_INDEX(place, ',', -1)) AS country,
#         DATE_FORMAT(`time`, '%Y-%m') AS year_month
#     FROM earthquakes
#     GROUP BY
#         TRIM(SUBSTRING_INDEX(place, ',', -1)),
#         DATE_FORMAT(`time`, '%Y-%m')
#     HAVING
#         SUM(depth_km < 70) > 0
#         AND
#         SUM(depth_km > 300) > 0;
#     """


elif question == "Query 22: Global Year-over-Year Growth":

    query = """
    SELECT 
        year,
        total_earthquakes,
        ROUND(
            ((total_earthquakes - LAG(total_earthquakes) OVER (ORDER BY year))
            / LAG(total_earthquakes) OVER (ORDER BY year)) * 100, 2
        ) AS growth_rate_percent
    FROM (
        SELECT YEAR(time) AS year,
                COUNT(*) AS total_earthquakes
        FROM earthquakes
        GROUP BY YEAR(time)
    ) AS yearly;
    """

elif question == "Query 23: Top 3 Most Seismically Active Regions":

    query = """
    SELECT 
        TRIM(SUBSTRING_INDEX(place, ',', -1)) AS region,
        COUNT(*) AS frequency,
        AVG(mag) AS avg_magnitude,
        (COUNT(*) * AVG(mag)) AS activity_score
    FROM earthquakes
    GROUP BY region
    ORDER BY activity_score DESC
    LIMIT 3;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)


# ======================================
# DEPTH, LOCATION & DISTANCE ANALYSIS
# ======================================

if question == "Query 24: Avg Depth Near Equator (±5°)":

    query = """
    SELECT 
        TRIM(SUBSTRING_INDEX(place, ',', -1)) AS country,
        AVG(depth_km) AS avg_depth
    FROM earthquakes
    WHERE latitude BETWEEN -5 AND 5
    GROUP BY country
    ORDER BY avg_depth DESC;
    """

elif question == "Query 25: Highest Shallow to Deep Ratio by Country":

    query = """
    SELECT country,
            shallow_count / NULLIF(deep_count, 0) AS shallow_deep_ratio
    FROM (
        SELECT 
            TRIM(SUBSTRING_INDEX(place, ',', -1)) AS country,
            SUM(CASE WHEN depth_km < 70 THEN 1 ELSE 0 END) AS shallow_count,
            SUM(CASE WHEN depth_km > 300 THEN 1 ELSE 0 END) AS deep_count
        FROM earthquakes
        GROUP BY country
    ) AS sub
    ORDER BY shallow_deep_ratio DESC
    LIMIT 10;
    """

elif question == "Query 26: Avg Magnitude Difference (Tsunami vs No Tsunami)":

    query = """
    SELECT 
        ABS(
            AVG(CASE WHEN tsunami = 1 THEN mag END) -
            AVG(CASE WHEN tsunami = 0 THEN mag END)
        ) AS avg_magnitude_difference
    FROM earthquakes;
    """

elif question == "Query 27: Lowest Data Reliability Events (Gap & RMS)":

    query = """
    SELECT id, description, gap, rms,
            (gap + rms) AS reliability_score
    FROM earthquakes
    ORDER BY reliability_score DESC
    LIMIT 10;
    """


elif question == "Query 28: Regions with Most Deep-Focus Earthquakes":

    query = """
    SELECT 
        TRIM(SUBSTRING_INDEX(place, ',', -1)) AS region,
        COUNT(*) AS deep_quake_count
    FROM earthquakes
    WHERE depth_km > 300
    GROUP BY region
    ORDER BY deep_quake_count DESC
    LIMIT 5;
    """

else:
    query = None

if query:
    df = run_query(query)
    st.dataframe(df, use_container_width=True)
