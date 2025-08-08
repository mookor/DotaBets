from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
from typing import Generator
import logging

logger = logging.getLogger(__name__)

class DatabaseManager:
    """Базовый класс для управления подключением к базе данных"""
    
    def __init__(self, db_path: str = "teams.db"):
        """
        Инициализация менеджера базы данных
        
        Args:
            db_path: Путь к файлу базы данных SQLite
        """
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}')
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
    
    def get_session(self) -> Session:
        """Получение новой сессии базы данных"""
        return self.SessionLocal()
    
    @contextmanager
    def get_session_context(self) -> Generator[Session, None, None]:
        """
        Контекстный менеджер для работы с сессией базы данных.
        Автоматически закрывает сессию и обрабатывает исключения.
        
        Yields:
            Session: Сессия базы данных
        """
        session = self.get_session()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Database error: {e}")
            raise
        finally:
            # Загружаем все атрибуты объектов перед отключением
            for obj in session:
                session.refresh(obj)
            # Отключаем все объекты от сессии перед закрытием
            session.expunge_all()
            session.close()
    
    def close(self):
        """Закрытие соединения с базой данных"""
        self.engine.dispose()
        logger.info("Database connection closed") 