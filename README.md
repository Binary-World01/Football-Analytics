
# ⚽ Football Performance Lab
### Interactive Football Player & Team Analytics Dashboard

> **Synthetic Data Notice:** All data in this project is synthetically generated for demonstration purposes only. It does not represent any real player, team, club, league, or competition.

An interactive, modern football performance analytics dashboard built with **Python, Streamlit, Pandas, NumPy, and Plotly**. Football Performance Lab transforms synthetic football statistics into interactive visual insights, enabling users to explore player performance, compare clubs, analyse positional contributions, and discover statistical trends across multiple seasons.

Designed with a premium dark-green sports analytics interface, the dashboard combines data exploration, performance metrics, interactive visualisations, and CSV exports in a single application.

---

## 📸 Dashboard Preview

> Add screenshots of your dashboard here after running the application.

| Dashboard Overview | Player Analysis |
|---|---|
| Add Overview screenshot | Add Player Analysis screenshot |

| Team Analysis | Position Analysis |
|---|---|
| Add Team Analysis screenshot | Add Position Analysis screenshot |

---

## ✨ Features

### 📊 1. Dashboard Overview
A centralised dashboard providing a snapshot of football performance across the selected dataset.

- Total players
- Total goals
- Total assists
- Total minutes played
- Average player rating
- Overall shot conversion percentage
- Goals and assists across seasons
- Squad composition by position
- Top 10 goal scorers
- Club efficiency comparison
- Club leaderboard

### 🧑‍💻 2. Player Analysis
Analyse individual player statistics and compare performances.

- Compare two players side-by-side
- Interactive radar chart with normalised statistics
- Goals and assists comparison
- Shots vs goals analysis
- Shot conversion percentage
- Player performance leaderboard
- Goal contribution analysis

### 🏆 3. Team Analysis
Evaluate and compare team performance.

- Total goals per club
- Team performance matrix
- Goals and assists comparison
- Club rating analysis
- Squad size comparison
- Position-wise goal contribution
- Club ranking table

### ⚽ 4. Position Analysis
Explore how players perform according to their playing position.

- Goalkeeper
- Defender
- Midfielder
- Forward
- Average goals and assists
- Average player rating
- Average tackles and interceptions
- Rating distribution box plots
- Goal distribution box plots
- Position-wise performance comparisons

### 🔎 5. Data Explorer
Explore and export the dataset.

- Search players and clubs
- Filter by playing position
- Interactive sortable data table
- View player statistics
- Export filtered records as CSV

### 🎨 6. Modern UI & UX

- Premium dark-green sports analytics theme
- Neon-green accents
- Responsive dashboard layout
- Interactive Plotly visualisations
- Custom-designed KPI cards
- Sidebar navigation and filtering
- Clean, data-focused interface

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web dashboard |
| Pandas | Data processing and analysis |
| NumPy | Synthetic data generation and numerical calculations |
| Plotly | Interactive charts and visualisations |
| CSV | Dataset storage and data export |

---

## 📁 Project Structure

```text
Football_Performance_Lab/
│
├── app.py
├── requirements.txt
├── football_players.csv
├── README.md
│
└── .gitignore
```

| File | Description |
|---|---|
| `app.py` | Main Streamlit dashboard application |
| `requirements.txt` | Required Python libraries |
| `football_players.csv` | Generated synthetic dataset |
| `README.md` | Project documentation |
| `.gitignore` | Files excluded from Git tracking |

The CSV dataset is automatically generated when it is not available.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip
- Git (optional)

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Football_Performance_Lab
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Dashboard

```bash
streamlit run app.py
```

### 5. Access the Application

Open your browser and visit:

```text
http://localhost:8501
```

---

## 📦 Dependencies

The project uses the following Python libraries:

```text
streamlit
numpy
pandas
plotly
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 📈 Dataset Information

The dashboard uses a reproducible synthetic dataset generated using NumPy.

| Attribute | Details |
|---|---|
| Total players | 100 unique players |
| Clubs | 10 fictional clubs |
| Positions | 4 |
| Seasons | 2021-22, 2022-23, 2023-24 |
| Random seed | 42 |
| Data source | Programmatically generated |
| Storage format | CSV |

The dataset contains multiple season records for players, resulting in approximately 200–240 records depending on the generated season distribution.

### Dataset Schema

| Column | Description |
|---|---|
| `player_id` | Unique player identifier |
| `player_name` | Player's full name |
| `team` | Fictional club name |
| `position` | Player's playing position |
| `season` | Season identifier |
| `age` | Player age |
| `appearances` | Matches played |
| `goals` | Total goals scored |
| `assists` | Total assists |
| `shots` | Total shots attempted |
| `shots_on_target` | Shots directed on target |
| `passes` | Total passes |
| `key_passes` | Key passes made |
| `tackles` | Total tackles |
| `interceptions` | Total interceptions |
| `saves` | Goalkeeper saves |
| `clean_sheets` | Clean sheet count |
| `yellow_cards` | Yellow cards |
| `red_cards` | Red cards |
| `minutes_played` | Total playing minutes |
| `player_rating` | Calculated performance rating |

---

## 🧮 Player Rating Calculation

The synthetic player rating is calculated using a weighted formula based on attacking contributions and disciplinary statistics.

```text
Rating = 5
       + 0.10 × Goals
       + 0.07 × Assists
       + 0.03 × Key Passes
       - 0.02 × Yellow Cards
       + Random Noise
```

The final rating is clipped within the range of **5.0 to 9.5**.

The rating formula is intended for demonstration purposes and is not an official football rating methodology.

---

## 🎯 Dashboard Navigation

| Dashboard Page | Purpose |
|---|---|
| Overview | Explore overall statistics and trends |
| Player Analysis | Compare players and analyse individual performance |
| Team Analysis | Evaluate team-level performance |
| Position Analysis | Compare performance across playing positions |
| Data Explorer | Search, filter and export player records |

Global filters allow users to select seasons, clubs, and playing positions.

---

## ☁️ Deployment — Streamlit Community Cloud

The dashboard can be deployed online using Streamlit Community Cloud.

### Steps

1. Upload the project files to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using your GitHub account.
4. Click **Create app** or **New app**.
5. Select your repository, branch, and `app.py`.
6. Deploy the application.

Ensure `requirements.txt` is included in the repository so that the deployment environment installs the required dependencies.

---

## 🔮 Future Enhancements

- Integration with real football datasets and APIs
- League and tournament-based filtering
- Advanced player scouting and ranking system
- Player performance prediction using Machine Learning
- Player profile pages
- Player age and development analysis
- Club-to-club comparison
- Expected Goals (xG) and Expected Assists (xA)
- Heatmaps and tactical visualisations
- PDF performance report generation
- Database integration
- Authentication and personalised dashboards

---

## 📚 Project Purpose

Football Performance Lab demonstrates the practical application of data analytics, data visualisation, Python programming, and interactive dashboard development.

The project focuses on transforming structured football statistics into meaningful visual insights while providing an intuitive interface for analysing player, team, and positional performance.

---

## ⚠️ Disclaimer

This project is developed for educational, portfolio, and demonstration purposes only.

All player names, club names, statistics, ratings, and records are synthetic. They do not represent real players, clubs, teams, leagues, or official football statistics.

Any resemblance to real individuals or organisations is coincidental.

---

### Built with Python 🐍, Streamlit 📊 & a passion for football ⚽
