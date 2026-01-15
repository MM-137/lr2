import sys
import argparse

def main():
    """Основная функция запуска игры."""
    parser = argparse.ArgumentParser(description='Мини-игра "Пати против Босса"')
    parser.add_argument('--cli', action='store_true', help='Запустить в режиме командной строки')
    parser.add_argument('--auto', action='store_true', help='Запустить автоматический бой')
    parser.add_argument('--seed', type=int, help='Seed для генератора случайных чисел')
    parser.add_argument('--save', type=str, help='Сохранить игру в указанный файл')
    parser.add_argument('--load', type=str, help='Загрузить игру из указанного файла')
    
    args = parser.parse_args()
    
    if args.cli or not any(vars(args).values()):
        # Запуск CLI интерфейса
        from cli import main as cli_main
        cli_main()
    else:
        # Запуск с параметрами командной строки
        from characters import Warrior, Mage, Healer, Rogue
        from boss import Boss
        from battle import Battle
        
        if args.load:
            # Загрузка сохранённой игры
            battle = Battle.load_state(args.load)
            if not battle:
                print(f"Не удалось загрузить игру из {args.load}")
                sys.exit(1)
        else:
            # Создание новой игры
            party = [
                Warrior("Воин", 2),
                Mage("Маг", 2),
                Healer("Целитель", 2),
                Rogue("Плут", 2)
            ]
            
            boss = Boss("Дракон", 5)
            battle = Battle(party, boss, args.seed)
        
        if args.auto:
            # Автоматический бой
            result = battle.auto_run()
            print(f"\nРезультат: {'Победа' if result else 'Поражение'}")
            print(f"Бой длился {battle.turn_number} ходов")
        else:
            # Пошаговый бой
            while battle.is_active:
                input("\nНажмите Enter для следующего хода...")
                battle.run_turn()
        
        if args.save:
            battle.save_state(args.save)

if __name__ == "__main__":
    main()

utils.py - Вспомогательные функции

import json
from typing import Any, Dict

def save_to_json(data: Any, filename: str) -> bool:
    """Сохранить данные в JSON файл."""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Ошибка сохранения: {e}")
        return False

def load_from_json(filename: str) -> Any:
    """Загрузить данные из JSON файла."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Ошибка загрузки: {e}")
        return None

def calculate_stats(base: int, level: int, multiplier: float = 1.0) -> int:
    """Рассчитать характеристики на основе уровня."""
    return int(base + (level - 1) * multiplier)

def format_hp_bar(current: int, max_hp: int, length: int = 20) -> str:
    """Форматировать HP в виде полоски."""
    if max_hp <= 0:
        return "[" + " " * length + "]"
    
    fill = int((current / max_hp) * length)
    bar = "█" * fill + "░" * (length - fill)
    return f"[{bar}] {current}/{max_hp}"

README.md
# Пати против Босса

Мини-игра на Python, демонстрирующая принципы объектно-ориентированного программирования.

## Особенности

- **4 класса персонажей**: Воин, Маг, Целитель, Плут
- **Босс с фазами**: Меняет стратегию в зависимости от HP
- **Система эффектов**: Баффы, дебаффы, щиты, DoT/HoT эффекты
- **Инвентарь**: Предметы для лечения и восстановления ресурсов
- **Сохранение/загрузка**: Сохранение состояния боя в JSON
- **Повторяемость**: Поддержка seed для генератора случайных чисел

## Запуск игры

### Режим командной строки (CLI)
```bash
python main.py –cli

Сохранение/загрузка
# Сохранение
python main.py --save battle.json

# Загрузка
python main.py --load battle.json