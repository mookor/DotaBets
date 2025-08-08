from typing import List, Optional, Dict, Any, Tuple
from sqlalchemy.orm import Session
from .models import Team, Match
from .base import DatabaseManager
import logging

logger = logging.getLogger(__name__)

class TeamRepository:
    """Репозиторий для работы с командами"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def add_team(self, team_data: Dict[str, Any]) -> Team:
        """
        Добавление новой команды
        
        Args:
            team_data: Словарь с данными команды
            
        Returns:
            Созданная команда
        """
        with self.db_manager.get_session_context() as session:
            team = Team(**team_data)
            session.add(team)
            session.flush()
            session.refresh(team)
            logger.info(f"Team added: {team.name} (ID: {team.team_id})")
            return team
    
    def get_team_by_id(self, team_id: int) -> Optional[Team]:
        """
        Получение команды по ID
        
        Args:
            team_id: ID команды
            
        Returns:
            Команда или None если не найдена
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).filter(Team.team_id == team_id).first()
    
    def get_team_by_name(self, name: str) -> Optional[Team]:
        """
        Получение команды по названию
        
        Args:
            name: Название команды
            
        Returns:
            Команда или None если не найдена
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).filter(Team.name == name).first()
    
    def get_all_teams(self) -> List[Team]:
        """
        Получение всех команд
        
        Returns:
            Список всех команд
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).all()
    
    def update_team(self, team_id: int, update_data: Dict[str, Any]) -> Optional[Team]:
        """
        Обновление данных команды
        
        Args:
            team_id: ID команды
            update_data: Словарь с обновляемыми данными
            
        Returns:
            Обновленная команда или None если не найдена
        """
        with self.db_manager.get_session_context() as session:
            team = session.query(Team).filter(Team.team_id == team_id).first()
            if team:
                for key, value in update_data.items():
                    if hasattr(team, key):
                        setattr(team, key, value)
                session.flush()
                session.refresh(team)
                logger.info(f"Team updated: {team.name} (ID: {team.team_id})")
                return team
            return None
    
    def delete_team(self, team_id: int) -> bool:
        """
        Удаление команды
        
        Args:
            team_id: ID команды
            
        Returns:
            True если команда была удалена, False если не найдена
        """
        with self.db_manager.get_session_context() as session:
            team = session.query(Team).filter(Team.team_id == team_id).first()
            if team:
                session.delete(team)
                logger.info(f"Team deleted: {team.name} (ID: {team.team_id})")
                return True
            return False
    
    def get_teams_by_rating_range(self, min_rating: float, max_rating: float) -> List[Team]:
        """
        Получение команд в диапазоне рейтинга
        
        Args:
            min_rating: Минимальный рейтинг
            max_rating: Максимальный рейтинг
            
        Returns:
            Список команд в диапазоне рейтинга
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).filter(
                Team.rating >= min_rating,
                Team.rating <= max_rating
            ).all()
    
    def get_top_teams(self, limit: int = 10) -> List[Team]:
        """
        Получение топ команд по рейтингу
        
        Args:
            limit: Количество команд
            
        Returns:
            Список топ команд
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).order_by(Team.rating.desc()).limit(limit).all()
    
    def search_teams_by_name(self, search_term: str) -> List[Team]:
        """
        Поиск команд по названию
        
        Args:
            search_term: Поисковый термин
            
        Returns:
            Список найденных команд
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).filter(
                Team.name.like(f'%{search_term}%')
            ).all()
    
    def get_teams_count(self) -> int:
        """
        Получение общего количества команд
        
        Returns:
            Количество команд в базе данных
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Team).count()
    
    def bulk_upsert_teams(self, teams_data: List[Dict[str, Any]]) -> Tuple[List[Team], int, int]:
        """
        Массовое добавление/обновление команд
        
        Args:
            teams_data: Список словарей с данными команд
            
        Returns:
            tuple: (Список всех команд, количество созданных, количество обновленных)
        """
        with self.db_manager.get_session_context() as session:
            teams = []
            created_count = 0
            updated_count = 0
            
            for team_data in teams_data:
                existing_team = session.query(Team).filter(Team.team_id == team_data['team_id']).first()
                
                if existing_team:
                    # Обновляем существующую команду
                    existing_team.rating = team_data['rating']
                    existing_team.wins = team_data.get('wins', existing_team.wins)
                    existing_team.losses = team_data.get('losses', existing_team.losses)
                    existing_team.last_match_time = team_data['last_match_time']
                    teams.append(existing_team)
                    updated_count += 1
                else:
                    # Создаем новую команду
                    new_team = Team(
                        team_id=team_data['team_id'],
                        rating=team_data['rating'],
                        wins=team_data.get('wins', 0),
                        losses=team_data.get('losses', 0),
                        last_match_time=team_data['last_match_time'],
                        name=team_data['name']
                    )
                    session.add(new_team)
                    teams.append(new_team)
                    created_count += 1
            
            session.flush()
            logger.info(f"Bulk upsert: {created_count} created, {updated_count} updated")
            return teams, created_count, updated_count


class MatchRepository:
    """Репозиторий для работы с матчами"""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
    
    def add_match(self, match_data: Dict[str, Any]) -> Match:
        """
        Добавление нового матча
        
        Args:
            match_data: Словарь с данными матча
            
        Returns:
            Созданный матч
        """
        with self.db_manager.get_session_context() as session:
            match = Match(**match_data)
            session.add(match)
            session.flush()
            session.refresh(match)
            logger.info(f"Match added: {match.match_id}")
            return match
    
    def get_match_by_id(self, match_id: int) -> Optional[Match]:
        """
        Получение матча по ID
        
        Args:
            match_id: ID матча
            
        Returns:
            Матч или None если не найден
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).filter(Match.match_id == match_id).first()
    
    def get_all_matches(self) -> List[Match]:
        """
        Получение всех матчей
        
        Returns:
            Список всех матчей
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).all()
    
    def get_matches_by_team(self, team_id: int) -> List[Match]:
        """
        Получение матчей команды
        
        Args:
            team_id: ID команды
            
        Returns:
            Список матчей команды
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).filter(
                (Match.team_1_id == team_id) | (Match.team_2_id == team_id)
            ).all()
    
    def get_matches_between_teams(self, team_1_id: int, team_2_id: int) -> List[Match]:
        """
        Получение матчей между двумя командами
        
        Args:
            team_1_id: ID первой команды
            team_2_id: ID второй команды
            
        Returns:
            Список матчей между командами
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).filter(
                ((Match.team_1_id == team_1_id) & (Match.team_2_id == team_2_id)) |
                ((Match.team_1_id == team_2_id) & (Match.team_2_id == team_1_id))
            ).all()
    
    def get_recent_matches(self, limit: int = 10) -> List[Match]:
        """
        Получение последних матчей
        
        Args:
            limit: Количество матчей
            
        Returns:
            Список последних матчей
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).order_by(Match.start_time.desc()).limit(limit).all()
    
    def get_matches_by_date_range(self, start_timestamp: int, end_timestamp: int) -> List[Match]:
        """
        Получение матчей в диапазоне дат
        
        Args:
            start_timestamp: Начальная дата (Unix timestamp)
            end_timestamp: Конечная дата (Unix timestamp)
            
        Returns:
            Список матчей в диапазоне дат
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).filter(
                Match.start_time >= start_timestamp,
                Match.start_time <= end_timestamp
            ).all()
    
    def update_match(self, match_id: int, update_data: Dict[str, Any]) -> Optional[Match]:
        """
        Обновление данных матча
        
        Args:
            match_id: ID матча
            update_data: Словарь с обновляемыми данными
            
        Returns:
            Обновленный матч или None если матч не найден
        """
        with self.db_manager.get_session_context() as session:
            match = session.query(Match).filter(Match.match_id == match_id).first()
            if match:
                for key, value in update_data.items():
                    if hasattr(match, key):
                        setattr(match, key, value)
                session.flush()
                session.refresh(match)
                logger.info(f"Match updated: {match.match_id}")
                return match
            return None
    
    def delete_match(self, match_id: int) -> bool:
        """
        Удаление матча
        
        Args:
            match_id: ID матча
            
        Returns:
            True если матч был удален, False если не найден
        """
        with self.db_manager.get_session_context() as session:
            match = session.query(Match).filter(Match.match_id == match_id).first()
            if match:
                session.delete(match)
                logger.info(f"Match deleted: {match_id}")
                return True
            return False
    
    def get_matches_count(self) -> int:
        """
        Получение общего количества матчей
        
        Returns:
            Количество матчей в базе данных
        """
        with self.db_manager.get_session_context() as session:
            return session.query(Match).count()
    
    def bulk_upsert_matches(self, matches_data: List[Dict[str, Any]]) -> Tuple[List[Match], int, int]:
        """
        Массовое добавление/обновление матчей
        
        Args:
            matches_data: Список словарей с данными матчей
            
        Returns:
            tuple: (Список всех матчей, количество созданных, количество обновленных)
        """
        with self.db_manager.get_session_context() as session:
            matches = []
            created_count = 0
            updated_count = 0
            
            for match_data in matches_data:
                existing_match = session.query(Match).filter(Match.match_id == match_data['match_id']).first()
                
                if existing_match:
                    # Обновляем существующий матч
                    for key, value in match_data.items():
                        if hasattr(existing_match, key):
                            setattr(existing_match, key, value)
                    matches.append(existing_match)
                    updated_count += 1
                else:
                    # Создаем новый матч
                    new_match = Match(**match_data)
                    session.add(new_match)
                    matches.append(new_match)
                    created_count += 1
            
            session.flush()
            logger.info(f"Bulk upsert matches: {created_count} created, {updated_count} updated")
            return matches, created_count, updated_count 