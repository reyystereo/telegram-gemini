from src.bootstrap.bootstrap import Bootstrap


def test_bootstrap_build_returns_application():

    bootstrap = Bootstrap()

    app = bootstrap.build()

    assert app is not None
