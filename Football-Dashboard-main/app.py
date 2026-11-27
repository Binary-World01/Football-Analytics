"""
FOOTBALL PERFORMANCE LAB
A premium dark-themed football analytics dashboard.
Synthetic demonstration data only — no real players or clubs.

Run:
    pip install -r requirements.txt
    streamlit run app.py
"""

from __future__ import annotations

import os
from typing import Iterable

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ---------------------------------------------------------------------
# Page setup and theme
# ---------------------------------------------------------------------
st.set_page_config(
    page_title="Football Performance Lab",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

BG = "#07110D"
SIDEBAR = "#0A1912"
PANEL = "#102219"
PANEL_2 = "#142B1E"
BORDER = "#203D2B"
GREEN = "#B7F36B"
GREEN_DARK = "#79C943"
MINT = "#55D6A5"
CYAN = "#57C7E8"
ORANGE = "#F5B95F"
RED = "#F07878"
WHITE = "#F2F7F2"
MUTED = "#9CB2A1"

POSITION_COLORS = {
    "Goalkeeper": ORANGE,
    "Defender": CYAN,
    "Midfielder": GREEN,
    "Forward": RED,
}

METRICS = [
    "appearances", "goals", "assists", "shots", "shots_on_target",
    "passes", "key_passes", "tackles", "interceptions", "saves",
    "clean_sheets", "yellow_cards", "red_cards", "minutes_played",
    "player_rating",
]

DISPLAY_COLUMNS = [
    "player_name", "team", "position", "season", "age", "appearances",
    "goals", "assists", "shots", "shots_on_target", "passes", "key_passes",
    "tackles", "interceptions", "saves", "clean_sheets", "yellow_cards",
    "red_cards", "minutes_played", "player_rating",
]

PLOT_LAYOUT = dict(
    paper_bgcolor=PANEL,
    plot_bgcolor=PANEL,
    font=dict(family="Inter, Segoe UI, sans-serif", color=WHITE, size=12),
    title=dict(font=dict(size=15, color=GREEN)),
    margin=dict(l=18, r=18, t=55, b=18),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        font=dict(color=MUTED),
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
    ),
    xaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER, tickfont=dict(color=MUTED)),
    yaxis=dict(gridcolor=BORDER, zerolinecolor=BORDER, tickfont=dict(color=MUTED)),
    hoverlabel=dict(bgcolor="#07110D", bordercolor=BORDER, font_color=WHITE),
)


def style_fig(fig: go.Figure, title: str | None = None) -> go.Figure:
    fig.update_layout(**PLOT_LAYOUT)
    if title:
        fig.update_layout(title_text=title)
    fig.update_xaxes(showline=False, zeroline=False)
    fig.update_yaxes(showline=False, zeroline=False)
    return fig


# ---------------------------------------------------------------------
# Synthetic data
# ---------------------------------------------------------------------
@st.cache_data
def generate_data() -> pd.DataFrame:
    rng = np.random.default_rng(42)
    teams = [
        "Northgate FC", "Southbank United", "Eastfield City", "Westpark Rangers",
        "Riverton Athletic", "Hillside Rovers", "Bayview Wanderers",
        "Lakeside Town", "Midvale Dynamo", "Coastal Stars",
    ]
    positions = ["Goalkeeper", "Defender", "Midfielder", "Forward"]
    first_names = [
        "James", "Luca", "Matteo", "Carlos", "Diego", "Marco", "Andre", "Kai",
        "Noel", "Emil", "Pablo", "Sergio", "Ivan", "Pierre", "Leandro", "Tiago",
        "Rafael", "Yusuf", "Omar", "Ryo", "Hiroshi", "Jin", "Felix", "Hugo",
        "Bastian", "Lukas", "Tobias", "Stefan", "Mikel", "Ander", "Xabi",
        "Roberto", "Alvaro", "Filippo", "Lorenzo", "Giovanni", "Daniele",
        "Cristiano", "Neymar", "Karim", "Antoine", "Kylian", "Erling",
        "Vinicius", "Pedri", "Gavi", "Jude", "Phil", "Mason", "Harry",
    ]
    last_names = [
        "Silva", "Muller", "Garcia", "Rossi", "Fernandez", "Okafor",
        "Takahashi", "Hernandez", "Becker", "Schmidt", "Diaz", "Moreira",
        "Pereira", "Santos", "Gomez", "Vargas", "Reyes", "Kim", "Nakamura",
        "Chen", "Lopez", "Martinez", "Sanchez", "Torres", "Ramirez",
        "Flores", "Mendoza", "Castillo", "Morales", "Ortega", "Ramos",
        "Delgado", "Castro", "Gutierrez", "Ruiz", "Alvarez", "Hoffmann",
        "Weber", "Wagner", "Fischer", "Schneider", "Meyer", "Braun",
        "Hartmann", "Lehmann", "Koch", "Wolf", "Richter", "Klein", "Schroeder",
    ]
    seasons = ["2021-22", "2022-23", "2023-24"]
    ranges = {
        "goals": {"Forward": (5, 30), "Midfielder": (1, 12), "Defender": (0, 5), "Goalkeeper": (0, 1)},
        "assists": {"Forward": (2, 15), "Midfielder": (3, 18), "Defender": (0, 7), "Goalkeeper": (0, 2)},
        "passes": {"Forward": (400, 1200), "Midfielder": (900, 2500), "Defender": (700, 2000), "Goalkeeper": (300, 1000)},
        "tackles": {"Forward": (5, 30), "Midfielder": (20, 80), "Defender": (40, 120), "Goalkeeper": (0, 5)},
        "interceptions": {"Forward": (2, 20), "Midfielder": (15, 60), "Defender": (30, 100), "Goalkeeper": (0, 3)},
    }

    names, used = [], set()
    while len(names) < 100:
        name = f"{rng.choice(first_names)} {rng.choice(last_names)}"
        if name not in used:
            used.add(name)
            names.append(name)

    team_assignments = [teams[i % len(teams)] for i in range(100)]
    rng.shuffle(team_assignments)
    pos_assignments = rng.choice(positions, size=100, p=[0.10, 0.30, 0.35, 0.25])
    rows = []

    for pid, (name, team, pos) in enumerate(zip(names, team_assignments, pos_assignments), 1):
        count = int(rng.choice([1, 2, 3], p=[0.20, 0.40, 0.40]))
        chosen_seasons = sorted(rng.choice(seasons, size=count, replace=False).tolist())
        age_start = int(rng.integers(18, 34))
        for season_index, season in enumerate(chosen_seasons):
            appearances = int(rng.integers(5, 39))
            goals = int(rng.integers(*ranges["goals"][pos], endpoint=True))
            assists = int(rng.integers(*ranges["assists"][pos], endpoint=True))
            shots = max(goals, int(rng.integers(goals, goals + max(2, goals * 3 + 11))))
            shots_on_target = int(rng.integers(goals, shots + 1))
            passes = int(rng.integers(*ranges["passes"][pos], endpoint=True))
            key_passes = int(rng.integers(0, max(2, passes // 20)))
            tackles = int(rng.integers(*ranges["tackles"][pos], endpoint=True))
            interceptions = int(rng.integers(*ranges["interceptions"][pos], endpoint=True))
            saves = int(rng.integers(30, 131)) if pos == "Goalkeeper" else 0
            clean_sheets = int(rng.integers(2, 16)) if pos in ("Goalkeeper", "Defender") else int(rng.integers(0, 5))
            yellow = int(rng.integers(0, 11))
            red = int(rng.integers(0, 4))
            minutes = appearances * int(rng.integers(65, 91))
            rating = 5 + .1 * goals + .07 * assists + .03 * key_passes - .02 * yellow + rng.uniform(-.3, .3)
            rows.append({
                "player_id": pid, "player_name": name, "team": team, "position": pos,
                "season": season, "age": min(age_start + season_index, 36),
                "appearances": appearances, "goals": goals, "assists": assists,
                "shots": shots, "shots_on_target": shots_on_target, "passes": passes,
                "key_passes": key_passes, "tackles": tackles, "interceptions": interceptions,
                "saves": saves, "clean_sheets": clean_sheets, "yellow_cards": yellow,
                "red_cards": red, "minutes_played": minutes,
                "player_rating": round(float(np.clip(rating, 5, 9.5)), 2),
            })
    return pd.DataFrame(rows)


@st.cache_data
def load_data() -> pd.DataFrame:
    path = "football_players.csv"
    if os.path.exists(path):
        try:
            df = pd.read_csv(path)
            if set(DISPLAY_COLUMNS).issubset(df.columns) and "player_id" in df.columns:
                return df
        except Exception:
            pass
    df = generate_data()
    df.to_csv(path, index=False)
    return df


# ---------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------
def inject_css():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
        :root {{ color-scheme: dark; }}
        html, body, [class*="css"] {{ font-family: 'DM Sans', sans-serif; }}
        .stApp {{ background: radial-gradient(ellipse at 75% -10%, #173923 0%, {BG} 42%); color: {WHITE}; }}
        [data-testid="stHeader"] {{ background: rgba(0,0,0,0); }}
        [data-testid="stSidebar"] {{ background: linear-gradient(180deg, {SIDEBAR}, #07110D); border-right: 1px solid {BORDER}; }}
        [data-testid="stSidebar"] * {{ color: {WHITE}; }}
        .block-container {{ padding-top: 2rem; padding-bottom: 3rem; max-width: 1500px; }}
        h1, h2, h3 {{ font-family: 'Space Grotesk', sans-serif !important; letter-spacing: -0.04em; }}
        h1 {{ color: {WHITE}; font-size: clamp(2rem, 4vw, 3rem) !important; }}
        h2, h3 {{ color: {GREEN} !important; }}
        p, label, .stMarkdown {{ color: {WHITE}; }}
        [data-testid="stMetric"] {{ background: linear-gradient(145deg, {PANEL_2}, {PANEL}); border: 1px solid {BORDER}; padding: 17px 18px; border-radius: 15px; box-shadow: 0 8px 24px rgba(0,0,0,.12); }}
        [data-testid="stMetricLabel"] {{ color: {MUTED} !important; font-size: .78rem !important; }}
        [data-testid="stMetricValue"] {{ color: {GREEN} !important; font-family: 'Space Grotesk', sans-serif; font-size: 1.8rem !important; }}
        [data-testid="stMetricDelta"] {{ font-size: .75rem; }}
        div[data-testid="stPlotlyChart"] {{ background: {PANEL}; border: 1px solid {BORDER}; border-radius: 15px; padding: 8px 8px 0 8px; }}
        div[data-testid="stDataFrame"] {{ border: 1px solid {BORDER}; border-radius: 12px; overflow: hidden; }}
        .hero {{ background: linear-gradient(110deg, rgba(183,243,107,.14), rgba(85,214,165,.04) 55%, rgba(16,34,25,.6)); border: 1px solid #36583B; padding: 26px 30px; border-radius: 20px; margin-bottom: 22px; }}
        .eyebrow {{ color: {GREEN}; font-size: .72rem; font-weight: 800; letter-spacing: .18em; text-transform: uppercase; }}
        .hero-title {{ font-family: 'Space Grotesk', sans-serif; font-size: 2.25rem; font-weight: 700; color: {WHITE}; margin: 5px 0 4px; }}
        .hero-sub {{ color: {MUTED}; font-size: .94rem; }}
        .section-kicker {{ color: {MUTED}; text-transform: uppercase; letter-spacing: .13em; font-size: .7rem; font-weight: 700; margin-bottom: -8px; }}
        .pill {{ display:inline-block; background:#1B3825; border:1px solid #36583B; color:{GREEN}; padding:5px 10px; border-radius:99px; font-size:.72rem; font-weight:700; }}
        div.stButton > button, div.stDownloadButton > button {{ background: {GREEN}; color: #0A160D; border: 0; border-radius: 9px; font-weight: 800; }}
        div.stButton > button:hover, div.stDownloadButton > button:hover {{ background: #D0FF8F; color: #07110D; }}
        [data-baseweb="select"] > div, [data-baseweb="input"] > div {{ background: {PANEL}; border-color: {BORDER}; }}
        [data-testid="stRadio"] label {{ padding: 5px 0; }}
        hr {{ border-color: {BORDER}; }}
        .small-note {{ color: {MUTED}; font-size: .78rem; }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------
def hero(title: str, subtitle: str, eyebrow: str = "PERFORMANCE INTELLIGENCE"):
    st.markdown(
        f"""
        <div class="hero">
          <div class="eyebrow">{eyebrow}</div>
          <div class="hero-title">{title}</div>
          <div class="hero-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def empty_state():
    st.warning("No records match the selected filters. Try selecting more seasons, teams or positions.")


def aggregate_players(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    agg = df.groupby(["player_id", "player_name", "team", "position"], as_index=False).agg(
        age=("age", "max"),
        appearances=("appearances", "sum"),
        goals=("goals", "sum"),
        assists=("assists", "sum"),
        shots=("shots", "sum"),
        shots_on_target=("shots_on_target", "sum"),
        passes=("passes", "sum"),
        key_passes=("key_passes", "sum"),
        tackles=("tackles", "sum"),
        interceptions=("interceptions", "sum"),
        saves=("saves", "sum"),
        clean_sheets=("clean_sheets", "sum"),
        minutes_played=("minutes_played", "sum"),
        player_rating=("player_rating", "mean"),
    )
    agg["player_rating"] = agg["player_rating"].round(2)
    agg["conversion_pct"] = np.where(agg["shots"] > 0, agg["goals"] / agg["shots"] * 100, 0).round(1)
    agg["goal_contributions"] = agg["goals"] + agg["assists"]
    return agg


def filters_sidebar(df: pd.DataFrame) -> dict:
    with st.sidebar:
        st.markdown("## ⚽ PERFORMANCE LAB")
        st.caption("FOOTBALL DATA • ANALYTICS")
        st.markdown("---")
        st.markdown("### FILTERS")
        seasons_all = sorted(df["season"].unique().tolist())
        seasons = st.multiselect("Season", seasons_all, default=seasons_all)
        team_source = df[df["season"].isin(seasons)] if seasons else df
        teams_all = sorted(team_source["team"].unique().tolist())
        teams = st.multiselect("Club", teams_all, default=teams_all)
        positions_all = sorted(df["position"].unique().tolist())
        positions = st.multiselect("Position", positions_all, default=positions_all)
        st.markdown("---")
        st.markdown("### NAVIGATION")
        page = st.radio(
            "Explore dashboard",
            ["Overview", "Player analysis", "Team analysis", "Position analysis", "Data explorer"],
            label_visibility="collapsed",
        )
        st.markdown("---")
        st.markdown(
            '<div class="small-note">DATASET STATUS<br><span class="pill">SYNTHETIC DEMO DATA</span><br><br>All players, clubs and statistics are fictional and generated for demonstration.</div>',
            unsafe_allow_html=True,
        )
    filtered = df.copy()
    if seasons:
        filtered = filtered[filtered["season"].isin(seasons)]
    if teams:
        filtered = filtered[filtered["team"].isin(teams)]
    if positions:
        filtered = filtered[filtered["position"].isin(positions)]
    return {"page": page, "data": filtered, "seasons": seasons, "teams": teams, "positions": positions}


def kpi_row(df: pd.DataFrame):
    players = df["player_id"].nunique()
    goals = int(df["goals"].sum())
    assists = int(df["assists"].sum())
    minutes = int(df["minutes_played"].sum())
    rating = df["player_rating"].mean()
    shots = int(df["shots"].sum())
    conversion = goals / shots * 100 if shots else 0
    c = st.columns(6)
    c[0].metric("PLAYERS", f"{players:,}")
    c[1].metric("GOALS", f"{goals:,}")
    c[2].metric("ASSISTS", f"{assists:,}")
    c[3].metric("MINUTES", f"{minutes:,}")
    c[4].metric("AVG RATING", f"{rating:.2f}" if players else "—")
    c[5].metric("CONVERSION", f"{conversion:.1f}%")


def chart_col(fig, title: str | None = None):
    st.plotly_chart(style_fig(fig, title), use_container_width=True, config={"displayModeBar": False})


# ---------------------------------------------------------------------
# Dashboard pages
# ---------------------------------------------------------------------
def page_overview(df: pd.DataFrame):
    hero("The beautiful game, <span style='color:#B7F36B'>decoded.</span>", "A complete view of player output, club performance and season trends.", "FOOTBALL PERFORMANCE OVERVIEW")
    if df.empty:
        empty_state()
        return
    kpi_row(df)
    st.markdown("")
    left, right = st.columns([1.15, 1])
    with left:
        season_goals = df.groupby("season", as_index=False).agg(goals=("goals", "sum"), assists=("assists", "sum"))
        fig = go.Figure()
        fig.add_trace(go.Bar(x=season_goals["season"], y=season_goals["goals"], name="Goals", marker_color=GREEN))
        fig.add_trace(go.Bar(x=season_goals["season"], y=season_goals["assists"], name="Assists", marker_color=CYAN))
        fig.update_layout(barmode="group")
        chart_col(fig, "Season output · goals & assists")
    with right:
        pos = df.groupby("position", as_index=False)["player_id"].nunique()
        fig = px.pie(pos, names="position", values="player_id", hole=.68,
                     color="position", color_discrete_map=POSITION_COLORS)
        fig.update_traces(textposition="outside", textinfo="label+percent", marker=dict(line=dict(color=PANEL, width=3)))
        chart_col(fig, "Squad composition")
    left, right = st.columns([1, 1.15])
    with left:
        top = df.groupby("player_name", as_index=False)["goals"].sum().nlargest(10, "goals").sort_values("goals")
        fig = px.bar(top, x="goals", y="player_name", orientation="h", text="goals",
                     color="goals", color_continuous_scale=[PANEL_2, GREEN])
        fig.update_traces(textposition="outside", marker_line_width=0)
        fig.update_layout(coloraxis_showscale=False)
        chart_col(fig, "Top 10 goal scorers")
    with right:
        team = df.groupby("team", as_index=False).agg(goals=("goals", "sum"), rating=("player_rating", "mean"))
        fig = px.scatter(team, x="goals", y="rating", size="goals", color="rating",
                         hover_name="team", color_continuous_scale=[GREEN_DARK, GREEN],
                         labels={"goals": "Total goals", "rating": "Average rating"})
        chart_col(fig, "Club efficiency · goals vs average rating")
    st.markdown("#### Season leaderboard")
    leaderboard = df.groupby("team", as_index=False).agg(
        Players=("player_id", "nunique"), Goals=("goals", "sum"),
        Assists=("assists", "sum"), Rating=("player_rating", "mean")
    ).sort_values("Goals", ascending=False)
    leaderboard["Rating"] = leaderboard["Rating"].round(2)
    st.dataframe(leaderboard, use_container_width=True, hide_index=True)


def page_players(df: pd.DataFrame):
    hero("Player analysis", "Compare individual output, attacking efficiency and all-round contribution.", "PLAYER INTELLIGENCE")
    if df.empty:
        empty_state()
        return
    players = aggregate_players(df)
    names = sorted(players["player_name"].tolist())
    if len(names) < 2:
        st.info("Select filters that include at least two players to compare.")
        return
    a, b = st.columns(2)
    player_a = a.selectbox("PLAYER A", names, index=0)
    player_b = b.selectbox("PLAYER B", names, index=1)
    pa = players[players["player_name"] == player_a].iloc[0]
    pb = players[players["player_name"] == player_b].iloc[0]
    st.markdown("#### Head-to-head snapshot")
    cols = st.columns(4)
    for col, label, key in zip(cols, ["Goals", "Assists", "Appearances", "Rating"],
                               ["goals", "assists", "appearances", "player_rating"]):
        col.metric(label, f"{pa[key]:.2f}" if key == "player_rating" else f"{int(pa[key]):,}", f"{(pb[key]-pa[key]):+.2f}" if key == "player_rating" else f"{int(pb[key]-pa[key]):+}")
    radar_keys = ["goals", "assists", "shots_on_target", "key_passes", "tackles", "player_rating"]
    radar_labels = ["Goals", "Assists", "Shots on target", "Key passes", "Tackles", "Rating"]
    max_values = players[radar_keys].max().replace(0, 1)
    fig = go.Figure()
    for row, color in [(pa, GREEN), (pb, CYAN)]:
        values = (row[radar_keys] / max_values).tolist()
        fig.add_trace(go.Scatterpolar(
            r=values + [values[0]], theta=radar_labels + [radar_labels[0]],
            fill="toself", name=row["player_name"],
            line=dict(color=color, width=2), fillcolor=color + "30",
        ))
    fig.update_layout(
        polar=dict(bgcolor=PANEL, radialaxis=dict(visible=True, range=[0, 1], gridcolor=BORDER, color=MUTED),
                   angularaxis=dict(gridcolor=BORDER, color=WHITE)),
    )
    chart_col(fig, "Player profile comparison · normalised")
    left, right = st.columns(2)
    with left:
        scatter = players.copy()
        fig2 = px.scatter(scatter, x="assists", y="goals", color="position", size="appearances",
                          hover_name="player_name", color_discrete_map=POSITION_COLORS,
                          labels={"assists": "Assists", "goals": "Goals"}, size_max=24)
        chart_col(fig2, "Attacking contribution map")
    with right:
        fig3 = px.scatter(players, x="shots", y="goals", color="conversion_pct",
                          hover_name="player_name", size="appearances",
                          color_continuous_scale=[GREEN_DARK, GREEN],
                          labels={"shots": "Shots", "goals": "Goals", "conversion_pct": "Conversion %"})
        chart_col(fig3, "Shot volume vs goal output")
    st.markdown("#### Player leaderboard")
    ranking = players.sort_values(["goal_contributions", "player_rating"], ascending=False)
    st.dataframe(ranking[["player_name", "team", "position", "appearances", "goals", "assists",
                          "goal_contributions", "conversion_pct", "player_rating"]],
                 use_container_width=True, hide_index=True)


def page_teams(df: pd.DataFrame):
    hero("Team analysis", "Benchmark clubs across scoring, creativity, squad depth and average rating.", "CLUB INTELLIGENCE")
    if df.empty:
        empty_state()
        return
    teams = df.groupby("team", as_index=False).agg(
        Players=("player_id", "nunique"), Goals=("goals", "sum"),
        Assists=("assists", "sum"), Appearances=("appearances", "sum"),
        Rating=("player_rating", "mean"), Minutes=("minutes_played", "sum")
    )
    teams["Rating"] = teams["Rating"].round(2)
    left, right = st.columns(2)
    with left:
        fig = px.bar(teams.sort_values("Goals"), x="Goals", y="team", orientation="h",
                     color="Goals", color_continuous_scale=[PANEL_2, GREEN], text="Goals")
        fig.update_layout(coloraxis_showscale=False)
        chart_col(fig, "Goals by club")
    with right:
        fig = px.scatter(teams, x="Goals", y="Rating", size="Players", color="Assists",
                         hover_name="team", color_continuous_scale=[CYAN, GREEN],
                         labels={"Rating": "Average rating", "Goals": "Total goals", "Assists": "Total assists"})
        chart_col(fig, "Club performance matrix")
    pos_team = df.groupby(["team", "position"], as_index=False)["goals"].sum()
    fig = px.bar(pos_team, x="team", y="goals", color="position", barmode="stack",
                 color_discrete_map=POSITION_COLORS, labels={"team": "Club", "goals": "Goals"})
    fig.update_layout(xaxis_tickangle=-25)
    chart_col(fig, "Scoring contribution by position")
    st.markdown("#### Club ranking")
    st.dataframe(teams.sort_values("Goals", ascending=False), use_container_width=True, hide_index=True)


def page_positions(df: pd.DataFrame):
    hero("Position analysis", "Understand how each role contributes across attack, defence and overall rating.", "TACTICAL INTELLIGENCE")
    if df.empty:
        empty_state()
        return
    agg = df.groupby("position", as_index=False).agg(
        Players=("player_id", "nunique"), Goals=("goals", "mean"),
        Assists=("assists", "mean"), Tackles=("tackles", "mean"),
        Interceptions=("interceptions", "mean"), Rating=("player_rating", "mean"),
        Saves=("saves", "mean"), KeyPasses=("key_passes", "mean")
    ).round(2)
    cols = st.columns(len(agg))
    for col, (_, row) in zip(cols, agg.iterrows()):
        with col:
            st.markdown(f"**{row['position']}**")
            col.metric("Players", int(row["Players"]))
            col.metric("Avg rating", f"{row['Rating']:.2f}")
            col.metric("Avg goals", f"{row['Goals']:.1f}")
    left, right = st.columns(2)
    with left:
        fig = px.box(df, x="position", y="player_rating", color="position",
                     color_discrete_map=POSITION_COLORS, points="outliers")
        chart_col(fig, "Player rating distribution")
    with right:
        fig = px.box(df, x="position", y="goals", color="position",
                     color_discrete_map=POSITION_COLORS, points="outliers")
        chart_col(fig, "Goals distribution")
    long = agg.melt(id_vars="position", value_vars=["Goals", "Assists", "Tackles", "Interceptions"],
                    var_name="Metric", value_name="Average")
    fig = px.bar(long, x="position", y="Average", color="Metric", barmode="group",
                 color_discrete_sequence=[GREEN, CYAN, ORANGE, RED])
    chart_col(fig, "Average output by role")
    st.dataframe(agg, use_container_width=True, hide_index=True)


def page_data(df: pd.DataFrame):
    hero("Data explorer", "Search, sort, inspect and export the currently filtered dataset.", "DATA WORKSPACE")
    if df.empty:
        empty_state()
        return
    search_col, pos_col = st.columns([2, 1])
    query = search_col.text_input("Search player or club", placeholder="Type a name or club...")
    selected_pos = pos_col.selectbox("Position filter", ["All"] + sorted(df["position"].unique().tolist()))
    view = df[DISPLAY_COLUMNS].copy()
    if query:
        mask = view["player_name"].str.contains(query, case=False, na=False) | view["team"].str.contains(query, case=False, na=False)
        view = view[mask]
    if selected_pos != "All":
        view = view[view["position"] == selected_pos]
    st.caption(f"{len(view):,} records shown")
    st.dataframe(
        view,
        use_container_width=True,
        hide_index=True,
        column_config={
            "player_rating": st.column_config.NumberColumn("Rating", format="%.2f"),
            "minutes_played": st.column_config.NumberColumn("Minutes", format="%d"),
        },
    )
    csv = view.to_csv(index=False).encode("utf-8")
    st.download_button("⬇ Download filtered CSV", csv, "football_analytics_export.csv", "text/csv")
    st.markdown('<p class="small-note">Export includes only the rows currently visible in this table.</p>', unsafe_allow_html=True)


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
def main():
    inject_css()
    df = load_data()
    nav = filters_sidebar(df)
    filtered = nav["data"]

    # Compact top bar
    left, right = st.columns([3, 1])
    with left:
        st.markdown('<span class="eyebrow">MATCH DATA • PLAYER METRICS • CLUB INSIGHTS</span>', unsafe_allow_html=True)
    with right:
        st.markdown(f'<div style="text-align:right;color:{MUTED};font-size:.78rem">Showing <b style="color:{GREEN}">{len(filtered):,}</b> season records</div>', unsafe_allow_html=True)

    page = nav["page"]
    if page == "Overview":
        page_overview(filtered)
    elif page == "Player analysis":
        page_players(filtered)
    elif page == "Team analysis":
        page_teams(filtered)
    elif page == "Position analysis":
        page_positions(filtered)
    else:
        page_data(filtered)

    st.markdown("---")
    st.markdown(
        '<div class="small-note" style="text-align:center">FOOTBALL PERFORMANCE LAB · DEMONSTRATION DASHBOARD · ALL DATA IS SYNTHETIC</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
