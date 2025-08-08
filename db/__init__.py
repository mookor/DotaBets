# """
# Устаревший файл db.py - используйте новый модуль db вместо этого.

# Для обратной совместимости импортируем основные классы из нового модуля.
# """

# import warnings

# # Импортируем из нового модуля для обратной совместимости
# from db.database import TeamsDatabase
# from db.models import Team, Match, Base

# # Предупреждение о том, что файл устарел
# warnings.warn(
#     "db.py устарел. Используйте новый модуль db: from db import TeamsDatabase, Team, Match",
#     DeprecationWarning,
#     stacklevel=2
# )

# # Экспортируем для обратной совместимости
# __all__ = ['TeamsDatabase', 'Team', 'Match', 'Base']