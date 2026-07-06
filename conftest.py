import pytest

@pytest.fixture
def posts_data():
    return {
        "title": "Mi primer posteo en esta pagina",
        "body": "buenas tardes a todos",
        "userId": 1
    }


@pytest.fixture
def users_data():
    return{
        "name": "Cristian Nahuel ",
        "username":"Enriquez",
        "email":"nahuel@gmail.com"
    }

def posts_data_updated():
    return {
        "title": "Post editado",
        "body": "Este post fue editado",
        "userId": 1
    }


def pytest_html_report_title(report):
    report.title = "API JSONPLACEHOLDER - POST"