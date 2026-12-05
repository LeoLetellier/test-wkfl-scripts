from src.test_wkfl_scripts.hello import hello


def test_hello():
    assert hello("name") == "Hello name!", (
        "hello function does not yield correct result"
    )
