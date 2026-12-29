import collections
import importlib
import subprocess
import sys

import pytest

from serpens.chapter import chapter_3_dicts as dicts


@pytest.fixture
def clean_index():
    dicts.index.clear()
    yield dicts.index
    dicts.index.clear()


@pytest.fixture
def text_file(tmp_path, monkeypatch):
    path = tmp_path / "words.txt"
    path.write_text("the cat\nThe dog, the end\n", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["prog", str(path)])
    return path


def test_importing_has_no_side_effects(capsys):
    importlib.reload(dicts)

    assert capsys.readouterr().out == ""


def test_read_text_indexes_word_locations(clean_index, text_file, capsys):
    dicts.read_text()

    assert clean_index["the"] == [(1, 1), (2, 10)]
    assert clean_index["cat"] == [(1, 5)]
    assert clean_index["The"] == [(2, 1)]


def test_read_text_prints_words_sorted_case_insensitively(
    clean_index, text_file, capsys
):
    dicts.read_text()
    lines = capsys.readouterr().out.splitlines()

    assert [line.split(" ", 1)[0] for line in lines] == [
        "cat",
        "dog",
        "end",
        "the",
        "The",
    ]
    assert lines[0] == "cat [(1, 5)]"


def test_read_text_counts_only_word_characters(
    clean_index, tmp_path, monkeypatch, capsys
):
    path = tmp_path / "punct.txt"
    path.write_text("don't-stop\n", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["prog", str(path)])

    dicts.read_text()

    assert sorted(clean_index) == ["don", "stop", "t"]


def test_str_key_dict_missing_str_key_raises():
    d = dicts.StrKeyDict()

    with pytest.raises(KeyError, match="'missing'"):
        d["missing"]


def test_str_key_dict_missing_non_str_key_is_looked_up_as_str():
    d = dicts.StrKeyDict({"1": "one"})

    assert d[1] == "one"


def test_str_key_dict_missing_non_str_key_error_uses_str_key():
    d = dicts.StrKeyDict()

    with pytest.raises(KeyError) as excinfo:
        d[2]

    assert excinfo.value.args == ("2",)


def test_str_key_dict_stores_non_str_key_as_str():
    d = dicts.StrKeyDict()
    d[1] = "one"

    assert d.data == {"1": "one"}
    assert d["1"] == "one"


def test_str_key_dict_contains_converts_key():
    d = dicts.StrKeyDict({"1": "one"})

    assert 1 in d
    assert "1" in d
    assert 2 not in d


def test_str_key_dict_get_default_for_missing():
    d = dicts.StrKeyDict()

    assert d.get(3, "fallback") == "fallback"


def test_str_key_dict_constructor_converts_keys():
    d = dicts.StrKeyDict({1: "a", "b": "c"})

    assert d.data == {"1": "a", "b": "c"}


def test_str_key_dict_del_with_non_str_key_fails_documented_quirk():
    # Questionable: __setitem__ and __contains__ convert keys to str, but
    # UserDict.__delitem__ does not, so deleting by a non-str key raises.
    d = dicts.StrKeyDict()
    d[1] = "one"

    with pytest.raises(KeyError):
        del d[1]


def test_str_key_dict_is_user_dict():
    assert issubclass(dicts.StrKeyDict, collections.UserDict)


def test_module_run_as_script_prints_word_index(tmp_path):
    path = tmp_path / "words.txt"
    path.write_text("the cat\nThe dog, the end\n", encoding="utf-8")

    result = subprocess.run(
        [sys.executable, "-m", "serpens.chapter.chapter_3_dicts", str(path)],
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == (
        "cat [(1, 5)]\n"
        "dog [(2, 5)]\n"
        "end [(2, 14)]\n"
        "the [(1, 1), (2, 10)]\n"
        "The [(2, 1)]\n"
    )
