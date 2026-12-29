import importlib
import importlib.metadata
import subprocess
import sys

main_module = importlib.import_module("serpens.main")


def test_main_prints_greeting(capsys):
    main_module.main()

    assert capsys.readouterr().out == "Hello World, again version 38\n"


def test_module_run_as_script_prints_greeting():
    result = subprocess.run(
        [sys.executable, "-m", "serpens.main"],
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == "Hello World, again version 38\n"


def test_serpens_script_points_to_main():
    (entry,) = [
        ep
        for ep in importlib.metadata.entry_points(group="console_scripts")
        if ep.name == "serpens"
    ]

    assert entry.value == "serpens.main:main"
    assert entry.load() is main_module.main
