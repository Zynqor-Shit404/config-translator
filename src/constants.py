"""Разрешение ссылок на константы на этапе трансляции."""
from .ast_nodes import ConstantReference, DictionaryNode
from .errors import ConfigSemanticError


def resolve_configuration(declarations, root):
    """Подставляет константы и возвращает обычный вложенный словарь."""
    constants = {}
    for name, value in declarations:
        if name in constants:
            raise ConfigSemanticError(
                f"Константа '{name}' объявлена повторно."
            )
        constants[name] = value

    resolved_constants = {}
    resolving = set()

    def resolve_name(name):
        if name in resolved_constants:
            return resolved_constants[name]
        if name not in constants:
            raise ConfigSemanticError(
                f"Константа '{name}' не объявлена."
            )
        if name in resolving:
            raise ConfigSemanticError(
                f"Обнаружена циклическая ссылка на константу '{name}'."
            )
        resolving.add(name)
        result = resolve_value(constants[name])
        resolving.remove(name)
        resolved_constants[name] = result
        return result

    def resolve_value(value):
        if isinstance(value, ConstantReference):
            return resolve_name(value.name)
        if isinstance(value, DictionaryNode):
            result = {}
            for key, nested_value in value.pairs:
                if key in result:
                    raise ConfigSemanticError(
                        f"Ключ '{key}' повторяется в одном словаре."
                    )
                result[key] = resolve_value(nested_value)
            return result
        return value

    return resolve_value(root)
