
import pytest
import project


def test_random_x_y():
    x, y = project.random_x_y()

    assert 1 <= x <= 100
    assert 1 <= y <= 20
    assert isinstance(x, int)
    assert isinstance(y, int)


def test_operator_select():
    operator = project.operator_select()

    assert operator in ["+", "-", "*", "//", "%"]



def test_get_high_score(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("score.csv", "w") as file:
        file.write("20")

    assert project.get_high_score() == 20


def test_get_high_score_missing_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert project.get_high_score() == 0


def test_get_high_score_empty_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("score.csv", "w") as file:
        file.write("")

    assert project.get_high_score() == 0


def test_get_high_score_invalid_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    with open("score.csv", "w") as file:
        file.write("hello")

    assert project.get_high_score() == 0


def test_save_high_score(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    project.save_high_score(30)

    with open("score.csv") as file:
        assert file.read() == "30"
