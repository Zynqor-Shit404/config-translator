"""Узлы внутреннего представления конфигурационного языка."""
from dataclasses import dataclass


@dataclass(frozen=True)
class ConstantReference:
    """Ссылка на константу вида ?[name]."""
    name: str


@dataclass
class DictionaryNode:
    """Словарь сохраняет пары до проверки повторяющихся ключей."""
    pairs: list[tuple[str, object]]
