from streamlit.testing.v1 import AppTest


def test_app_runs():
    app = AppTest.from_file("../app.py", default_timeout=120).run()
    assert not app.exception
    app.checkbox[0].check().run()
    assert not app.exception
