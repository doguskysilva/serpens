import importlib
import subprocess
import sys

from serpens.chapter import chapter2


def test_importing_has_no_side_effects(capsys):
    importlib.reload(chapter2)

    assert capsys.readouterr().out == ""


def test_main_prints_only_western_hemisphere_cities(capsys):
    chapter2.main()

    assert capsys.readouterr().out == (
        f"{'':15} | {'latitude':>9} | {'longitude':>9}\n"
        "Mexico City     |   19.4333 |  -99.1333\n"
        "New York-Newark |   40.8086 |  -74.0204\n"
        "São Paulo       |  -23.5478 |  -46.6358\n"
    )


def test_metro_areas_contains_eastern_cities_excluded_from_output():
    names = [record[0] for record in chapter2.metro_areas]

    assert names == [
        "Tokyo",
        "Delhi NCR",
        "Mexico City",
        "New York-Newark",
        "São Paulo",
    ]


def test_module_run_as_script_prints_table():
    result = subprocess.run(
        [sys.executable, "-m", "serpens.chapter.chapter2"],
        capture_output=True,
        text=True,
        check=True,
    )

    assert "Mexico City" in result.stdout
