"""Ошибки учебного конфигурационного транслятора."""


class ConfigError(Exception):
    """Базовая ошибка обработки конфигурации."""


class ConfigSyntaxError(ConfigError):
    """Ошибка синтаксиса входного текста."""


class ConfigSemanticError(ConfigError):
    """Ошибка смысла конструкции: имя, константа или ключ."""


class ConfigOutputError(ConfigError):
    """Ошибка формирования выходного TOML."""
