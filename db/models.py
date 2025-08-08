from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from typing import Dict, Any

Base = declarative_base()

class Team(Base):
    """Модель команды для базы данных"""
    __tablename__ = 'teams'
    
    team_id = Column(Integer, primary_key=True)
    rating = Column(Float, nullable=False)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    last_match_time = Column(Integer, nullable=False)  # Unix timestamp
    name = Column(String(255), nullable=False)
    
    def __repr__(self):
        return f"<Team(id={self.team_id}, name='{self.name}', rating={self.rating})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование объекта в словарь"""
        return {
            'team_id': self.team_id,
            'rating': self.rating,
            'wins': self.wins,
            'losses': self.losses,
            'last_match_time': self.last_match_time,
            'name': self.name
        }
    
    @property
    def last_match_datetime(self) -> datetime:
        """Преобразование Unix timestamp в datetime объект"""
        return datetime.fromtimestamp(self.last_match_time)
    
    @property
    def win_rate(self) -> float:
        """Расчет процента побед"""
        total_games = self.wins + self.losses
        if total_games == 0:
            return 0.0
        return (self.wins / total_games) * 100


class Match(Base):
    """Модель матча для базы данных"""
    __tablename__ = 'matches'
    
    match_id = Column(Integer, primary_key=True)
    team_1_id = Column(Integer, nullable=False)
    team_2_id = Column(Integer, nullable=False)
    team_1_name = Column(String(255), nullable=False)
    team_2_name = Column(String(255), nullable=False)
    team_1_win = Column(Boolean, nullable=False)
    team_2_win = Column(Boolean, nullable=False)
    duration = Column(Integer, nullable=False)  # Продолжительность в секундах
    team_1_score = Column(Integer, default=0)
    team_2_score = Column(Integer, default=0)

    start_time = Column(Integer, nullable=False)  # Unix timestamp
    end_time = Column(Integer, nullable=False)    # Unix timestamp

    # Герои Radiant команды
    radiant_hero_1 = Column(Integer, nullable=True)
    radiant_hero_2 = Column(Integer, nullable=True)
    radiant_hero_3 = Column(Integer, nullable=True)
    radiant_hero_4 = Column(Integer, nullable=True)
    radiant_hero_5 = Column(Integer, nullable=True)
    
    # Герои Dire команды
    dire_hero_6 = Column(Integer, nullable=True)
    dire_hero_7 = Column(Integer, nullable=True)
    dire_hero_8 = Column(Integer, nullable=True)
    dire_hero_9 = Column(Integer, nullable=True)
    dire_hero_10 = Column(Integer, nullable=True)

    # Игроки Radiant команды
    radiant_player_1 = Column(Integer, nullable=True) 
    radiant_player_2 = Column(Integer, nullable=True) 
    radiant_player_3 = Column(Integer, nullable=True) 
    radiant_player_4 = Column(Integer, nullable=True) 
    radiant_player_5 = Column(Integer, nullable=True) 
    
    # Игроки Dire команды
    dire_player_6 = Column(Integer, nullable=True) 
    dire_player_7 = Column(Integer, nullable=True) 
    dire_player_8 = Column(Integer, nullable=True) 
    dire_player_9 = Column(Integer, nullable=True) 
    dire_player_10 = Column(Integer, nullable=True) 

    patch = Column(Integer, nullable=False, default=1)
    
    def __repr__(self):
        return f"<Match(id={self.match_id}, {self.team_1_name} vs {self.team_2_name})>"
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование объекта в словарь"""
        return {
            'match_id': self.match_id,
            'team_1_id': self.team_1_id,
            'team_2_id': self.team_2_id,
            'team_1_name': self.team_1_name,
            'team_2_name': self.team_2_name,
            'team_1_win': self.team_1_win,
            'team_2_win': self.team_2_win,
            'duration': self.duration,
            'team_1_score': self.team_1_score,
            'team_2_score': self.team_2_score,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'radiant_hero_1': self.radiant_hero_1,
            'radiant_hero_2': self.radiant_hero_2,
            'radiant_hero_3': self.radiant_hero_3,
            'radiant_hero_4': self.radiant_hero_4,
            'radiant_hero_5': self.radiant_hero_5,
            'dire_hero_6': self.dire_hero_6,
            'dire_hero_7': self.dire_hero_7,
            'dire_hero_8': self.dire_hero_8,
            'dire_hero_9': self.dire_hero_9,
            'dire_hero_10': self.dire_hero_10,
            'radiant_player_1': self.radiant_player_1,
            'radiant_player_2': self.radiant_player_2,
            'radiant_player_3': self.radiant_player_3,
            'radiant_player_4': self.radiant_player_4,
            'radiant_player_5': self.radiant_player_5,
            'dire_player_6': self.dire_player_6,
            'dire_player_7': self.dire_player_7,
            'dire_player_8': self.dire_player_8,
            'dire_player_9': self.dire_player_9,
            'dire_player_10': self.dire_player_10,
            'patch': self.patch
        }
    
    @property
    def start_datetime(self) -> datetime:
        """Преобразование Unix timestamp в datetime объект"""
        return datetime.fromtimestamp(self.start_time)
    
    @property
    def end_datetime(self) -> datetime:
        """Преобразование Unix timestamp в datetime объект"""
        return datetime.fromtimestamp(self.end_time)
    
    @property
    def duration_minutes(self) -> int:
        """Продолжительность матча в минутах"""
        return self.duration // 60
    
    @property
    def winner_name(self) -> str:
        """Название команды-победителя"""
        return self.team_1_name if self.team_1_win else self.team_2_name
    
    @property
    def winner_id(self) -> int:
        """ID команды-победителя"""
        return self.team_1_id if self.team_1_win else self.team_2_id 