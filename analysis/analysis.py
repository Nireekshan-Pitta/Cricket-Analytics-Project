import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parent.parent
file_path = project_path / "dataset" / "1529235.csv"

df = pd.read_csv(file_path)

# Calculate total runs in each innings
df["extras"] = df["extras"].fillna(0)

df["total_runs"] = df["runs_off_bat"] + df["extras"]

innings_scores = df.groupby("innings")["total_runs"].sum()

print("=" * 40)
print("       INNINGS-WISE SCORE")
print("=" * 40)

for innings, runs in innings_scores.items():
    print(f"Innings {innings}: {runs} runs")

print("=" * 40)
print("\n" + "=" * 45)
print("       TEAM-WISE SCORECARD")
print("=" * 45)

team_scores = (
    df.groupby(["innings", "batting_team"])["total_runs"]
    .sum()
)

print(team_scores)

print("\n" + "=" * 45)
print("         EXTRAS ANALYSIS")
print("=" * 45)

extras_summary = df.groupby("batting_team")["extras"].sum()

print(extras_summary)

# Asitha Fernando Wicket Analysis

wickets = df[
    df["wicket_type"].notna() &
    (df["wicket_type"] != "")
]

am_wickets = wickets[
    wickets["bowler"].str.strip() == "AM Fernando"
]

print("\nASITHA FERNANDO")
print("Total dismissals:", len(am_wickets))
print(am_wickets[["bowler", "wicket_type", "player_dismissed"]])

# TOP 5 RUN SCORERS

top_batsmen = (
    df.groupby("striker")["runs_off_bat"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\n" + "=" * 45)
print("          TOP 5 BATSMEN")
print("=" * 45)

print(top_batsmen)

# TOP 5 BOWLERS

wickets = df[
    df["wicket_type"].notna() &
    (df["wicket_type"] != "")
]

top_bowlers = (
    wickets.groupby("bowler")
    .size()
    .sort_values(ascending=False)
    .head(5)
)

print("\n" + "=" * 45)
print("          TOP 5 BOWLERS")
print("=" * 45)

print(top_bowlers)

# BOWLING ECONOMY RATE

bowling_stats = df.groupby("bowler").agg(
    runs_conceded=("total_runs", "sum"),
    balls_bowled=("ball", "count")
)

bowling_stats["economy"] = (
    bowling_stats["runs_conceded"] /
    bowling_stats["balls_bowled"]
) * 6

bowling_stats = bowling_stats.sort_values("economy")

print("\n" + "=" * 45)
print("       BOWLING ECONOMY RATE")
print("=" * 45)

print(bowling_stats.round(2))

# BATTING STRIKE RATE ANALYSIS

batting_stats = df.groupby("striker").agg(
    runs=("runs_off_bat", "sum"),
    balls_faced=("ball", "count")
)

batting_stats["strike_rate"] = (
    batting_stats["runs"] / batting_stats["balls_faced"]
) * 100

batting_stats = batting_stats.sort_values(
    "strike_rate", ascending=False
)

print("\n" + "=" * 45)
print("       BATTING STRIKE RATE")
print("=" * 45)

print(batting_stats.round(2).head(10))

# PLAYER PERFORMANCE COMPARISON

top_5_players = df.groupby("striker")["runs_off_bat"].sum().nlargest(5).index

player_comparison = df[
    df["striker"].isin(top_5_players)
].groupby("striker").agg(
    total_runs=("runs_off_bat", "sum"),
    fours=("runs_off_bat", lambda x: (x == 4).sum()),
    sixes=("runs_off_bat", lambda x: (x == 6).sum())
)

player_comparison["strike_rate"] = batting_stats.loc[
    player_comparison.index, "strike_rate"
]

player_comparison = player_comparison.sort_values(
    "total_runs", ascending=False
)

print("\n" + "=" * 55)
print("       TOP 5 PLAYER PERFORMANCE")
print("=" * 55)

print(player_comparison.round(2))

# PROFESSIONAL TOP 5 BATSMEN CHART

import matplotlib.pyplot as plt

top_5 = (
    df.groupby("striker")["runs_off_bat"]
    .sum()
    .nlargest(5)
    .sort_values()
)

plt.style.use("dark_background")

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.barh(
    top_5.index,
    top_5.values,
    color="#00BFFF",
    edgecolor="white"
)

ax.set_title(
    "TOP 5 RUN SCORERS | INDIA vs SRI LANKA",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Total Runs", fontsize=12)
ax.set_ylabel("Players", fontsize=12)

ax.bar_label(
    bars,
    padding=8,
    fontsize=12,
    fontweight="bold"
)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()


# TOP 5 BOWLERS CHART

import matplotlib.pyplot as plt

wickets = df[
    df["wicket_type"].notna() &
    (df["wicket_type"] != "")
]

top_5_bowlers = (
    wickets.groupby("bowler")
    .size()
    .nlargest(5)
    .sort_values()
)

fig, ax = plt.subplots(figsize=(12, 7))

bars = ax.barh(
    top_5_bowlers.index,
    top_5_bowlers.values,
    color="#FF9933",
    edgecolor="white"
)

ax.set_title(
    "TOP 5 WICKET TAKERS | INDIA vs SRI LANKA",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Wickets")
ax.set_ylabel("Bowlers")

ax.bar_label(bars, padding=8, fontsize=12)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()

# TEAM RUNS COMPARISON

team_runs = df.groupby("batting_team")["total_runs"].sum()

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.bar(
    team_runs.index,
    team_runs.values,
    edgecolor="white"
)

ax.set_title(
    "INDIA vs SRI LANKA - TOTAL RUNS",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_ylabel("Total Runs")

ax.bar_label(bars, padding=5, fontsize=13, fontweight="bold")

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()

# BOUNDARIES COMPARISON

boundary_data = df.groupby("batting_team").agg(
    fours=("runs_off_bat", lambda x: (x == 4).sum()),
    sixes=("runs_off_bat", lambda x: (x == 6).sum())
)

ax = boundary_data.plot(
    kind="bar",
    figsize=(10, 6),
    edgecolor="white"
)

ax.set_title(
    "INDIA vs SRI LANKA - BOUNDARIES",
    fontsize=16,
    fontweight="bold"
)

ax.set_xlabel("Teams")
ax.set_ylabel("Number of Boundaries")

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()
plt.show()

# TOP PLAYER PERFORMANCE

top_batsman = df.groupby("striker")["runs_off_bat"].sum().idxmax()

top_runs = df.groupby("striker")["runs_off_bat"].sum().max()

top_sixes = df[df["runs_off_bat"] == 6].groupby(
    "striker"
).size().sort_values(ascending=False)

top_fours = df[df["runs_off_bat"] == 4].groupby(
    "striker"
).size().sort_values(ascending=False)

print("\n===== TOP PLAYER PERFORMANCE =====")

print("Top Run Scorer:", top_batsman)
print("Total Runs:", top_runs)

print("\nMost Sixes:")
print(top_sixes.head(3))

print("\nMost Fours:")
print(top_fours.head(3))

# ACCURATE BOWLER WICKETS

non_bowler_dismissals = [
    "run out",
    "retired hurt",
    "retired out",
    "obstructing the field"
]

bowler_wickets = df[
    df["wicket_type"].notna() &
    (~df["wicket_type"].str.lower().str.strip().isin(
        non_bowler_dismissals
    ))
]

top_5_bowlers = (
    bowler_wickets.groupby("bowler")
    .size()
    .sort_values(ascending=False)
    .head(5)
)

print("\n===== TOP 5 BOWLERS =====")
print(top_5_bowlers)

import pandas as pd
import os

# Load Dataset
file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "1529235.csv"
)

df = pd.read_csv(file_path)

# Handle missing values
df["runs_off_bat"] = df["runs_off_bat"].fillna(0)
df["extras"] = df["extras"].fillna(0)

# Identify actual boundaries
df["non_boundary"] = df["non_boundary"].fillna(0)

# Calculate boundary runs
df["four_runs"] = (
    (df["runs_off_bat"] == 4) &
    (df["non_boundary"] == 0)
) * 4

df["six_runs"] = (
    (df["runs_off_bat"] == 6) &
    (df["non_boundary"] == 0)
) * 6

# Group by batting team
team_analysis = df.groupby("batting_team").agg(
    total_bat_runs=("runs_off_bat", "sum"),
    extras=("extras", "sum"),
    fours_runs=("four_runs", "sum"),
    sixes_runs=("six_runs", "sum"),
    total_fours=("four_runs", lambda x: (x == 4).sum()),
    total_sixes=("six_runs", lambda x: (x == 6).sum())
)

# Calculate other batting runs
team_analysis["other_runs"] = (
    team_analysis["total_bat_runs"]
    - team_analysis["fours_runs"]
    - team_analysis["sixes_runs"]
)

# Calculate total runs
team_analysis["total_runs"] = (
    team_analysis["total_bat_runs"]
    + team_analysis["extras"]
)

print("\n========== RUN DISTRIBUTION ANALYSIS ==========")

print(team_analysis.to_string())

print("\n========== TEAM RUN SUMMARY ==========")

for team, row in team_analysis.iterrows():

    print(f"\nTeam: {team}")
    print(f"Total Runs: {row['total_runs']}")
    print(f"Fours: {row['total_fours']} ({row['fours_runs']} runs)")
    print(f"Sixes: {row['total_sixes']} ({row['sixes_runs']} runs)")
    print(f"Other Batting Runs: {row['other_runs']}")
    print(f"Extras: {row['extras']}")

print("\n========== ANALYSIS COMPLETED ==========")



# =====================================
# BOWLING PERFORMANCE ANALYSIS
# =====================================

import pandas as pd
import os

file_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "dataset",
    "1529235.csv"
)

df = pd.read_csv(file_path)

# Handle missing values
for col in ["runs_off_bat", "extras", "wides",
            "noballs", "byes", "legbyes", "penalty"]:
    df[col] = df[col].fillna(0)

# Runs charged to the bowler
df["bowler_runs"] = (
    df["runs_off_bat"] + df["wides"] + df["noballs"]
)

# Legal deliveries
df["legal_balls"] = (
    (df["wides"] == 0) & (df["noballs"] == 0)
).astype(int)

# Wickets credited to the bowler
excluded = [
    "run out",
    "retired hurt",
    "retired out",
    "obstructing the field"
]

df["bowler_wicket"] = (
    df["wicket_type"].notna() &
    ~df["wicket_type"].str.lower().isin(excluded)
).astype(int)

# Group bowling statistics
bowling = df.groupby("bowler").agg(
    runs_conceded=("bowler_runs", "sum"),
    legal_balls=("legal_balls", "sum"),
    wickets=("bowler_wicket", "sum")
)

# Calculate overs and economy
bowling["overs"] = (
    bowling["legal_balls"] // 6
    + (bowling["legal_balls"] % 6) / 10
)

bowling["economy"] = (
    bowling["runs_conceded"] /
    (bowling["legal_balls"] / 6)
).round(2)

bowling["strike_rate"] = (
    bowling["legal_balls"] /
    bowling["wickets"].replace(0, float("nan"))
).round(2)

# Top 5 bowlers
top_bowlers = bowling.sort_values(
    by="wickets",
    ascending=False
).head(5)

print("\n========== TOP 5 BOWLING PERFORMANCE ==========")
print(top_bowlers.to_string())

print("\n========== BOWLING ANALYSIS COMPLETED ==========")


batter_runs = df.groupby("striker")["runs_off_bat"].sum()

print("\n===== BKG MENDIS RUNS =====")
print(batter_runs.get("BKG Mendis", "Player not found"))

print("\n========== TOP 5 BATSMEN ==========")

batting = df.groupby("striker").agg(
    runs=("runs_off_bat", "sum"),
    fours=("runs_off_bat", lambda x: (x == 4).sum()),
    sixes=("runs_off_bat", lambda x: (x == 6).sum())
)

print(batting.sort_values("runs", ascending=False).head(5))