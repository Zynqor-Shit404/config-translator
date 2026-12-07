"""Проверки основных конструкций варианта 11."""
import pytest

from src.errors import ConfigSemanticError, ConfigSyntaxError
from src.translator import ConfigTranslator


def translate(source):
    return ConfigTranslator().translate(source)


def test_octal_number_is_written_as_decimal():
    result = translate("@{ port = 0o20; }")
    assert "port = 16" in result


def test_nested_dictionaries():
    result = translate(
        "@{ server = @{ port = 0o50; }; }"
    )
    assert "[server]" in result
    assert "port = 40" in result


def test_single_line_comment():
    result = translate("# comment\n@{ port = 0o10; }")
    assert "port = 8" in result


def test_multiline_comment():
    result = translate("/* first\nsecond */ @{ port = 0o10; }")
    assert "port = 8" in result


def test_constant_substitution():
    result = translate(
        "port_value: 0o50;\n@{ port = ?[port_value]; }"
    )
    assert "port = 40" in result


def test_constants_can_reference_other_constants():
    result = translate(
        "base: 0o10;\ncopy: ?[base];\n@{ port = ?[copy]; }"
    )
    assert "port = 8" in result


def test_undefined_constant_is_reported():
    with pytest.raises(ConfigSemanticError, match="не объявлена"):
        translate("@{ port = ?[missing]; }")


def test_duplicate_dictionary_key_is_reported():
    with pytest.raises(ConfigSemanticError, match="повторяется"):
        translate("@{ port = 0o10; port = 0o11; }")


def test_duplicate_constant_is_reported():
    with pytest.raises(ConfigSemanticError, match="повторно"):
        translate("port: 0o10; port: 0o11; @{ port = 0o12; }")


def test_invalid_syntax_is_reported():
    with pytest.raises(ConfigSyntaxError):
        translate("@{ port = 0o8; }")


def test_invalid_identifier_is_reported():
    with pytest.raises(ConfigSyntaxError):
        translate("@{ Port = 0o10; }")


def test_empty_dictionary():
    assert translate("@{}") == ""
