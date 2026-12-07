"Синтаксический разбор учебного конфигурационного языка варианта 11."
from lark import Lark, Transformer, UnexpectedInput, v_args

from .ast_nodes import ConstantReference, DictionaryNode
from .errors import ConfigSyntaxError

GRAMMAR = r"""
    start: constant_decl* dictionary

    constant_decl: NAME ":" value ";"
    dictionary: "@{" pair* "}"
    pair: NAME "=" value ";"

    ?value: OCTAL           -> octal
          | reference
          | dictionary

    reference: "?[" NAME "]"

    NAME: /[_a-z]+/
    OCTAL: /0[oO][0-7]+/

    %import common.WS
    %ignore WS
    %ignore /#[^\n]*/
    %ignore /\/\*(?s:.*?)\*\//
"""


@v_args(inline=True)
class _BuildTree(Transformer):
    "Преобразует дерево Lark в простые Python-объекты."

    def octal(self, token):
        return int(str(token), 8)

    def reference(self, name):
        return ConstantReference(str(name))

    def pair(self, name, value):
        return str(name), value

    def dictionary(self, *pairs):
        return DictionaryNode(list(pairs))

    def constant_decl(self, name, value):
        return str(name), value

    def start(self, *items):
        declarations = list(items[:-1])
        root = items[-1]
        return declarations, root


class ConfigParser:
    "Парсер учебного конфигурационного языка на базе Lark."

    def __init__(self):
        self._parser = Lark(
            GRAMMAR,
            parser="lalr",
            start="start",
            maybe_placeholders=False,
        )

    def parse(self, source: str):
        "Разбирает исходный текст и возвращает объявления и корневой словарь."
        try:
            tree = self._parser.parse(source)
            return _BuildTree().transform(tree)
        except UnexpectedInput as error:
            context = error.get_context(source, span=35).strip()
            message = (
                f"Синтаксическая ошибка: строка {error.line}, "
                f"столбец {error.column}.\n{context}"
            )
            raise ConfigSyntaxError(message) from error
