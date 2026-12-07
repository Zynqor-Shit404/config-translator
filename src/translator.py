"Преобразование входного языка в TOML."
import tomli_w

from .constants import resolve_configuration
from .errors import ConfigOutputError
from .parser import ConfigParser


class ConfigTranslator:
    "Полный конвейер: разбор, подстановка констант, сериализация TOML."

    def __init__(self):
        self._parser = ConfigParser()

    def translate(self, source: str) -> str:
        declarations, root = self._parser.parse(source)
        data = resolve_configuration(declarations, root)
        try:
            return tomli_w.dumps(data)
        except (TypeError, ValueError) as error:
            raise ConfigOutputError(
                f"Не удалось сформировать TOML: {error}"
            ) from error
