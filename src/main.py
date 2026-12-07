"""Точка входа CLI. Вход читается из stdin, TOML выводится в stdout."""
import argparse
import sys

from .errors import ConfigError
from .translator import ConfigTranslator


def build_argument_parser():
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Транслятор учебного конфигурационного языка в TOML."
    )
    return parser


def main():
    """Читает конфигурацию из stdin и печатает TOML в stdout."""
    build_argument_parser().parse_args()
    source = sys.stdin.read()
    try:
        result = ConfigTranslator().translate(source)
    except ConfigError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
