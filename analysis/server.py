import sqlite3
import os
import json

from urllib.parse import urlparse, parse_qs
from http.server import HTTPServer, SimpleHTTPRequestHandler


# =====================================
# PROJECT PATHS
# =====================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "cricket_analytics.db")

DASHBOARD_DIR = os.path.join(BASE_DIR, "dashboard")


# =====================================
# SERVER HANDLER
# =====================================

class CricketHandler(SimpleHTTPRequestHandler):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DASHBOARD_DIR, **kwargs)

    def send_json(self, data):

        response = json.dumps(data).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):

        parsed = urlparse(self.path)
        path = parsed.path

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # =====================================
        # 1. DASHBOARD API
        # =====================================

        if path == "/api/dashboard":

            cursor.execute("""
                SELECT *
                FROM matches
                LIMIT 1
            """)

            match = cursor.fetchone()

            cursor.execute("""
                SELECT player_name, runs, fours, sixes
                FROM players
                ORDER BY runs DESC
                LIMIT 5
            """)

            players = cursor.fetchall()

            cursor.execute("""
                SELECT bowler_name, wickets, economy
                FROM bowlers
                ORDER BY wickets DESC
                LIMIT 5
            """)

            bowlers = cursor.fetchall()

            self.send_json({
                "match": match,
                "players": players,
                "bowlers": bowlers
            })

        # =====================================
        # 2. BOWLING API
        # =====================================

        elif path == "/api/bowling":

            cursor.execute("""
                SELECT
                    bowler,

                    SUM(
                        COALESCE(runs_off_bat, 0)
                        + COALESCE(wides, 0)
                        + COALESCE(noballs, 0)
                    ),

                    SUM(
                        CASE
                            WHEN COALESCE(wides, 0) = 0
                            AND COALESCE(noballs, 0) = 0
                            THEN 1
                            ELSE 0
                        END
                    ),

                    SUM(
                        CASE
                            WHEN wicket_type IS NOT NULL
                            AND wicket_type NOT IN (
                                'run out',
                                'retired hurt',
                                'retired out',
                                'obstructing the field'
                            )
                            THEN 1
                            ELSE 0
                        END
                    )

                FROM deliveries
                GROUP BY bowler
                ORDER BY 4 DESC
            """)

            rows = cursor.fetchall()

            bowling_data = []

            for bowler, runs, balls, wickets in rows:

                overs = f"{balls // 6}.{balls % 6}"

                economy = round(
                    (runs / balls) * 6, 2
                ) if balls else 0

                strike_rate = round(
                    balls / wickets, 2
                ) if wickets else 0

                bowling_data.append({
                    "bowler": bowler,
                    "runs_conceded": runs,
                    "legal_balls": balls,
                    "wickets": wickets,
                    "overs": overs,
                    "economy": economy,
                    "strike_rate": strike_rate
                })

            self.send_json({
                "bowling": bowling_data
            })

        # =====================================
        # 3. RUN DISTRIBUTION API
        # =====================================

        elif path == "/api/run-distribution":

            cursor.execute("""
                SELECT
                    batting_team,
                    SUM(runs_off_bat),
                    SUM(extras),

                    SUM(
                        CASE WHEN runs_off_bat = 4
                        THEN 1 ELSE 0 END
                    ),

                    SUM(
                        CASE WHEN runs_off_bat = 6
                        THEN 1 ELSE 0 END
                    )

                FROM deliveries
                GROUP BY batting_team
            """)

            rows = cursor.fetchall()

            distribution = []

            for team, bat_runs, extras, fours, sixes in rows:

                bat_runs = bat_runs or 0
                extras = extras or 0
                fours = fours or 0
                sixes = sixes or 0

                distribution.append({
                    "team": team,
                    "total_runs": bat_runs + extras,
                    "bat_runs": bat_runs,
                    "extras": extras,
                    "fours": fours,
                    "sixes": sixes,
                    "fours_runs": fours * 4,
                    "sixes_runs": sixes * 6,
                    "other_runs": bat_runs - (fours * 4) - (sixes * 6)
                })

            self.send_json({
                "run_distribution": distribution
            })

        # =====================================
        # 4. MATCH INSIGHTS API
        # =====================================

        elif path == "/api/insights":

            cursor.execute("""
                SELECT striker, SUM(runs_off_bat) AS total_runs
                FROM deliveries
                GROUP BY striker
                ORDER BY total_runs DESC
                LIMIT 1
            """)

            top_scorer = cursor.fetchone()

            cursor.execute("""
                SELECT bowler, COUNT(*) AS wickets
                FROM deliveries
                WHERE wicket_type IS NOT NULL
                AND wicket_type NOT IN (
                    'run out',
                    'retired hurt',
                    'retired out',
                    'obstructing the field'
                )
                GROUP BY bowler
                ORDER BY wickets DESC
                LIMIT 1
            """)

            top_bowler = cursor.fetchone()

            cursor.execute("""
                SELECT striker, COUNT(*) AS fours
                FROM deliveries
                WHERE runs_off_bat = 4
                GROUP BY striker
                ORDER BY fours DESC
                LIMIT 1
            """)

            most_fours = cursor.fetchone()

            cursor.execute("""
                SELECT striker, COUNT(*) AS sixes
                FROM deliveries
                WHERE runs_off_bat = 6
                GROUP BY striker
                ORDER BY sixes DESC
                LIMIT 1
            """)

            most_sixes = cursor.fetchone()

            cursor.execute("""
                SELECT winner, winning_margin
                FROM matches
                LIMIT 1
            """)

            result = cursor.fetchone()

            self.send_json({
                "top_scorer": top_scorer,
                "top_bowler": top_bowler,
                "most_fours": most_fours,
                "most_sixes": most_sixes,
                "match_result": result
            })

        # =====================================
        # 5. PLAYER SEARCH API
        # =====================================

        elif path == "/api/player":

            params = parse_qs(parsed.query)

            name = params.get("name", [""])[0]

            cursor.execute("""
                SELECT
                    striker,
                    SUM(runs_off_bat),

                    SUM(
                        CASE WHEN runs_off_bat = 4
                        THEN 1 ELSE 0 END
                    ),

                    SUM(
                        CASE WHEN runs_off_bat = 6
                        THEN 1 ELSE 0 END
                    ),

                    SUM(
                        CASE
                            WHEN COALESCE(wides, 0) = 0
                            AND COALESCE(noballs, 0) = 0
                            THEN 1
                            ELSE 0
                        END
                    )

                FROM deliveries

                WHERE LOWER(striker) LIKE LOWER(?)

                GROUP BY striker
            """, ("%" + name + "%",))

            rows = cursor.fetchall()

            players = []

            for player, runs, fours, sixes, balls in rows:

                strike_rate = round(
                    (runs / balls) * 100, 2
                ) if balls else 0

                players.append({
                    "player": player,
                    "runs": runs,
                    "fours": fours,
                    "sixes": sixes,
                    "balls_faced": balls,
                    "strike_rate": strike_rate
                })

            self.send_json({
                "players": players
            })

        # =====================================
        # 6. TEAM COMPARISON API
        # =====================================

        elif path == "/api/team-comparison":

            cursor.execute("""
                SELECT
                    batting_team,

                    SUM(
                        COALESCE(runs_off_bat, 0)
                        + COALESCE(extras, 0)
                    ),

                    SUM(
                        CASE WHEN runs_off_bat = 4
                        THEN 1 ELSE 0 END
                    ),

                    SUM(
                        CASE WHEN runs_off_bat = 6
                        THEN 1 ELSE 0 END
                    ),

                    SUM(COALESCE(extras, 0))

                FROM deliveries
                GROUP BY batting_team
            """)

            team_rows = cursor.fetchall()

            comparison = []

            for team, runs, fours, sixes, extras in team_rows:

                cursor.execute("""
                    SELECT
                        striker,
                        SUM(runs_off_bat)

                    FROM deliveries

                    WHERE batting_team = ?

                    GROUP BY striker
                    ORDER BY 2 DESC
                    LIMIT 1
                """, (team,))

                top_player = cursor.fetchone()

                comparison.append({
                    "team": team,
                    "runs": runs or 0,
                    "fours": fours or 0,
                    "sixes": sixes or 0,
                    "extras": extras or 0,
                    "top_batsman": top_player[0] if top_player else "N/A",
                    "top_runs": top_player[1] if top_player else 0
                })

            self.send_json({
                "team_comparison": comparison
            })

        # =====================================
        # 7. OVER-BY-OVER ANALYSIS API
        # =====================================

        elif path == "/api/over-analysis":

            cursor.execute("""
                SELECT
                    innings,
                    batting_team,
                    CAST(ball AS INTEGER) AS over_number,
                    SUM(
                        COALESCE(runs_off_bat, 0)
                        + COALESCE(extras, 0)
                    ) AS total_runs

                FROM deliveries

                GROUP BY
                    innings,
                    batting_team,
                    CAST(ball AS INTEGER)

                ORDER BY
                    innings,
                    over_number
            """)

            rows = cursor.fetchall()

            over_data = []

            for innings, team, over_number, runs in rows:

                over_data.append({
                    "innings": innings,
                    "team": team,
                    "over": over_number + 1,
                    "runs": runs or 0
                })

            self.send_json({
                "over_analysis": over_data
            })

        # =====================================
        # UNKNOWN API
        # =====================================

        else:

            conn.close()
            return super().do_GET()

        conn.close()


# =====================================
# START SERVER
# =====================================

server = HTTPServer(
    ("localhost", 8000),
    CricketHandler
)

print("================================")
print("CRICKET ANALYTICS SERVER STARTED")
print("================================")
print("Dashboard: http://localhost:8000")
print("Over Analysis API: http://localhost:8000/api/over-analysis")

server.serve_forever()