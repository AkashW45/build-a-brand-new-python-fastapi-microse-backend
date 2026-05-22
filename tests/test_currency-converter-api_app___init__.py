import pytest

def test_import_app_package():
    """Happy path: ensure the app package can be imported without error."""
    import app
    assert app is not None

def test_package_has_no_excess_symbols():
    """Edge case: empty __init__ should expose only default attributes."""
    import app
    # Default attributes present in any package
    allowed = {'__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__path__', '__spec__'}
    actual = set(dir(app))
    extra = actual - allowed
    assert not extra, f"Unexpected symbols in app package: {extra}"

def test_import_missing_submodule_raises_error():
    """Error path: importing a non-existent submodule should raise ImportError."""
    with pytest.raises(ImportError):
        from app import nonexistent_module