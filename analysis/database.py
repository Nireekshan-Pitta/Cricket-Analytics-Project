import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "cricket_analytics.db")

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

query = """
SELECT
    striker,
    SUM(runs_off_bat) AS total_runs

FROM deliveries

GROUP BY striker

HAVING SUM(runs_off_bat) = (
    SELECT MAX(player_runs)
    FROM (
        SELECT SUM(runs_off_bat) AS player_runs
        FROM deliveries
        GROUP BY striker
    )
);
"""

cursor.execute(query)

results = cursor.fetchall()

print("\n========== HIGHEST RUN SCORER ==========")

for row in results:
    print(row)

connection.close()