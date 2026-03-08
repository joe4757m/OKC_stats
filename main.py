from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from database import Base, engine, get_db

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