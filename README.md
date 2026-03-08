# OKC NBA API

A RESTful API to track the Oklahoma City Thunder roster and player stats. Built with **FastAPI** and **PostgreSQL**, using **SQLAlchemy** as the ORM and **Pydantic** for response validation and serialization.

---

## Database

Two tables backed by a PostgreSQL database:

**`roster`** — Active OKC players including rookies
| Column | Type |
|--------|------|
| jersey_no | String (PK) |
| player_name | String |
| position | String |
| height | String |
| weight | String |
| birth_date | String |
| birth_country | String |
| years_exp | String |
| college | String |

**`players`** — Per-game stats for each player
| Column | Type |
|--------|------|
| player_name | String (PK) |
| position | String |
| field_goal_pct | String |
| rebounds_per_game | String |
| assists_per_game | String |
| steals_per_game | String |
| blocks_per_game | String |
| turnovers_per_game | String |
| points_per_game | String |

---

## Endpoints

### Roster

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/players` | Get all active players on the roster |
| `GET` | `/players/position/{position}` | Get players filtered by position (e.g. `PG`, `SG`, `SF`, `PF`, `C`) |

### Stats

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/stats` | Get per-game stats for all players |
| `GET` | `/stats/position/{position}` | Get stats filtered by position |
| `GET` | `/stats/top?stat={stat}&limit={n}` | Get top N players ranked by a given stat |

#### Valid `stat` values for `/stats/top`:
- `points_per_game`
- `assists_per_game`
- `rebounds_per_game`
- `steals_per_game`
- `blocks_per_game`
- `turnovers_per_game`
- `field_goal_pct`

---

## Setup

```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary
uvicorn main:app --reload
```

Interactive API docs available at `http://localhost:8000/docs`
