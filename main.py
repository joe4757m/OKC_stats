from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from database import Base, engine, get_db

from sqlalchemy import Column, Integer, String, Float, desc

app = FastAPI(title="NBA API")

class Roster(Base):
    __tablename__ = "roster"

    jersey_no      = Column(String, primary_key=True, index=True)
    player_name    = Column(String)
    position       = Column(String)
    height         = Column(String)
    weight         = Column(String)
    birth_date     = Column(String)
    birth_country  = Column(String)
    years_exp      = Column(String)
    college        = Column(String)

Base.metadata.create_all(bind=engine)


class PlayerOut(BaseModel):
    jersey_no:     Optional[str] = None
    player_name:   Optional[str] = None
    position:      Optional[str] = None
    height:        Optional[str] = None
    weight:        Optional[str] = None
    birth_date:    Optional[str] = None
    birth_country: Optional[str] = None
    years_exp:     Optional[str] = None
    college:       Optional[str] = None

    class Config:
        from_attributes = True


STAT_COLUMNS = {
    "points_per_game":    "points_per_game",
    "assists_per_game":   "assists_per_game",
    "rebounds_per_game":  "rebounds_per_game",
    "steals_per_game":    "steals_per_game",
    "blocks_per_game":    "blocks_per_game",
    "turnovers_per_game": "turnovers_per_game",
    "field_goal_pct":     "field_goal_pct",
}

class Players(Base):
    __tablename__ = "players"

    player_name        = Column(String, primary_key=True, index=True)
    position           = Column(String)
    field_goal_pct     = Column(String)
    rebounds_per_game  = Column(String)
    assists_per_game   = Column(String)
    steals_per_game    = Column(String)
    blocks_per_game    = Column(String)
    turnovers_per_game = Column(String)
    points_per_game    = Column(String)

Base.metadata.create_all(bind=engine)

class PlayersOut(BaseModel):
    player_name:        Optional[str]   = None
    position:           Optional[str]   = None
    field_goal_pct:     Optional[str] = None
    rebounds_per_game:  Optional[str] = None
    assists_per_game:   Optional[str] = None
    steals_per_game:    Optional[str] = None
    blocks_per_game:    Optional[str] = None
    turnovers_per_game: Optional[str] = None
    points_per_game:    Optional[str] = None

    class Config:
        from_attributes = True

@app.get("/")
def root():
    return {"message": "NBA API is running"}


@app.get("/players", response_model=list[PlayerOut])
def get_all_players(db: Session = Depends(get_db)):
    return db.query(Roster).all()


@app.get("/players/position/{position}", response_model=list[PlayerOut])
def get_players_by_position(position: str, db: Session = Depends(get_db)):
    players = db.query(Roster).filter(Roster.position == position).all()
    if not players:
        raise HTTPException(status_code=404, detail=f"No players found for position '{position}'")
    return players

@app.get("/stats", response_model=list[PlayersOut])
def get_all_stats(db: Session = Depends(get_db)):
    return db.query(Players).all()


@app.get("/stats/position/{position}", response_model=list[PlayersOut])
def get_stats_by_position(position: str, db: Session = Depends(get_db)):
    result = db.query(Players).filter(Players.position == position).all()
    if not result:
        raise HTTPException(status_code=404, detail=f"No players found for position '{position}'")
    return result


@app.get("/stats/top", response_model=list[PlayersOut])
def get_top_players(
    stat: str = Query(..., description=f"Stat to rank by. Options: {', '.join(STAT_COLUMNS)}"),
    limit: int = Query(5, ge=1, le=20, description="Number of players to return"),
    db: Session = Depends(get_db)
):
    if stat not in STAT_COLUMNS:
        raise HTTPException(status_code=400, detail=f"Invalid stat. Choose from: {', '.join(STAT_COLUMNS)}")
    column = getattr(Players, STAT_COLUMNS[stat])
    return db.query(Players).order_by(desc(column)).limit(limit).all()