import subprocess
import sys
from pathlib import Path
import time


def run_step(description: str, args: list[str]) -> None:
    print(f"\n=== {description} ===")
    start = time.time()
    result = subprocess.run([sys.executable, *args], cwd=PROJECT_ROOT)
    elapsed = time.time() - start
    if result.returncode != 0:
        raise RuntimeError(f"Step failed: {description} (exit code {result.returncode})")
    print(f"--- {description} завершен за {elapsed:.1f} сек. ---")


PROJECT_ROOT = Path(__file__).resolve().parent


def main() -> None:
    # 1) Парсер данных
    run_step(
        "1/3 Парсинг данных (run_parser.py)",
        ["run_parser.py"],
    )

    # 2) Обучение моделей и сохранение *.pkl
    # Используем модульный запуск, чтобы корректно работали пакетные импорты
    run_step(
        "2/3 Обучение моделей (ML/models/train.py)",
        ["-m", "ML.models.train"],
    )

    # 3) Подбор весов ансамбля и сохранение результатов
    run_step(
        "3/3 Подбор весов ансамбля (ML/models/calculate_combinations.py)",
        ["-m", "ML.models.calculate_combinations"],
    )

    print("\nВсе шаги успешно выполнены.")


if __name__ == "__main__":
    main()


