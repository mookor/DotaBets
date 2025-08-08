from typing import List, Optional, Dict, Any, Tuple
from db.base import DatabaseManager
from db.repositories import TeamRepository, MatchRepository
from db.models import Team, Match, Base
import logging

logger = logging.getLogger(__name__)

class TeamsDatabase:
    """
    Основной класс для работы с базой данных команд и матчей.
    Предоставляет удобный интерфейс для всех операций с данными.
    """
    
    def __init__(self, db_path: str = "teams.db"):
        """
        Инициализация базы данных
        
        Args:
            db_path: Путь к файлу базы данных SQLite
        """
        self.db_manager = DatabaseManager(db_path)
        self.team_repo = TeamRepository(self.db_manager)
        self.match_repo = MatchRepository(self.db_manager)
        
        # Создаем таблицы если они не существуют
        self._create_tables()
        logger.info(f"Database initialized: {db_path}")
    
    def _create_tables(self):
        """Создание таблиц в базе данных"""
        Base.metadata.create_all(bind=self.db_manager.engine)
        logger.info("Database tables created/verified")
    
    # Методы для работы с командами
    def add_team(self, team_data: Dict[str, Any]) -> Team:
        """Добавление новой команды"""
        return self.team_repo.add_team(team_data)
    
    def get_team_by_id(self, team_id: int) -> Optional[Team]:
        """Получение команды по ID"""
        return self.team_repo.get_team_by_id(team_id)
    
    def get_team_by_name(self, name: str) -> Optional[Team]:
        """Получение команды по названию"""
        return self.team_repo.get_team_by_name(name)
    
    def get_all_teams(self) -> List[Team]:
        """Получение всех команд"""
        return self.team_repo.get_all_teams()
    
    def update_team(self, team_id: int, update_data: Dict[str, Any]) -> Optional[Team]:
        """Обновление данных команды"""
        return self.team_repo.update_team(team_id, update_data)
    
    def delete_team(self, team_id: int) -> bool:
        """Удаление команды"""
        return self.team_repo.delete_team(team_id)
    
    def get_teams_by_rating_range(self, min_rating: float, max_rating: float) -> List[Team]:
        """Получение команд в диапазоне рейтинга"""
        return self.team_repo.get_teams_by_rating_range(min_rating, max_rating)
    
    def get_top_teams(self, limit: int = 10) -> List[Team]:
        """Получение топ команд по рейтингу"""
        return self.team_repo.get_top_teams(limit)
    
    def search_teams_by_name(self, search_term: str) -> List[Team]:
        """Поиск команд по названию"""
        return self.team_repo.search_teams_by_name(search_term)
    
    def get_teams_count(self) -> int:
        """Получение общего количества команд"""
        return self.team_repo.get_teams_count()
    
    def bulk_upsert_teams(self, teams_data: List[Dict[str, Any]]) -> Tuple[List[Team], int, int]:
        """Массовое добавление/обновление команд"""
        return self.team_repo.bulk_upsert_teams(teams_data)
    
    def get_team_id_by_name(self, team_name: str) -> Optional[int]:
        """
        Получить ID команды по её названию
        
        Args:
            team_name: Название команды
            
        Returns:
            ID команды, если найдена, иначе None
        """
        team = self.get_team_by_name(team_name)
        return team.team_id if team else None
    
    # Методы для работы с матчами
    def add_match(self, match_data: Dict[str, Any]) -> Match:
        """Добавление нового матча"""
        return self.match_repo.add_match(match_data)
    
    def get_match_by_id(self, match_id: int) -> Optional[Match]:
        """Получение матча по ID"""
        return self.match_repo.get_match_by_id(match_id)
    
    def get_all_matches(self) -> List[Match]:
        """Получение всех матчей"""
        return self.match_repo.get_all_matches()
    
    def get_matches_by_team(self, team_id: int) -> List[Match]:
        """Получение матчей команды"""
        return self.match_repo.get_matches_by_team(team_id)
    
    def get_matches_between_teams(self, team_1_id: int, team_2_id: int) -> List[Match]:
        """Получение матчей между двумя командами"""
        return self.match_repo.get_matches_between_teams(team_1_id, team_2_id)
    
    def get_recent_matches(self, limit: int = 10) -> List[Match]:
        """Получение последних матчей"""
        return self.match_repo.get_recent_matches(limit)
    
    def get_matches_by_date_range(self, start_timestamp: int, end_timestamp: int) -> List[Match]:
        """Получение матчей в диапазоне дат"""
        return self.match_repo.get_matches_by_date_range(start_timestamp, end_timestamp)
    
    def update_match(self, match_id: int, update_data: Dict[str, Any]) -> Optional[Match]:
        """Обновление данных матча"""
        return self.match_repo.update_match(match_id, update_data)
    
    def delete_match(self, match_id: int) -> bool:
        """Удаление матча"""
        return self.match_repo.delete_match(match_id)
    
    def get_matches_count(self) -> int:
        """Получение общего количества матчей"""
        return self.match_repo.get_matches_count()
    
    def bulk_upsert_matches(self, matches_data: List[Dict[str, Any]]) -> Tuple[List[Match], int, int]:
        """Массовое добавление/обновление матчей"""
        return self.match_repo.bulk_upsert_matches(matches_data)
    
    def upsert_match(self, match_data: Dict[str, Any]) -> Tuple[Match, bool]:
        """
        Добавление или обновление матча
        
        Args:
            match_data: Словарь с данными матча
            
        Returns:
            tuple: (Матч, True если создан новый, False если обновлен существующий)
        """
        match_id = match_data.get('match_id')
        if not match_id:
            raise ValueError("match_id is required for upsert operation")
        
        existing_match = self.get_match_by_id(match_id)
        if existing_match:
            # Обновляем существующий матч
            updated_match = self.update_match(match_id, match_data)
            return updated_match, False
        else:
            # Создаем новый матч
            new_match = self.add_match(match_data)
            return new_match, True
    
    def upsert_team(self, team_data: Dict[str, Any]) -> Tuple[Team, bool]:
        """
        Добавление или обновление команды
        
        Args:
            team_data: Словарь с данными команды
            
        Returns:
            tuple: (Команда, True если создана новая, False если обновлена существующая)
        """
        team_id = team_data.get('team_id')
        if not team_id:
            raise ValueError("team_id is required for upsert operation")
        
        existing_team = self.get_team_by_id(team_id)
        if existing_team:
            # Обновляем существующую команду
            updated_team = self.update_team(team_id, team_data)
            return updated_team, False
        else:
            # Создаем новую команду
            new_team = self.add_team(team_data)
            return new_team, True
    
    def close(self):
        """Закрытие соединения с базой данных"""
        self.db_manager.close()
    
    def __enter__(self):
        """Поддержка контекстного менеджера"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Автоматическое закрытие соединения при выходе из контекста"""
        self.close() 