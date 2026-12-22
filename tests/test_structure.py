import importlib


def test_packages_are_importable():
    for name in ["src.data", "src.analytics", "src.app"]:
        importlib.import_module(name)
