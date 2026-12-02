from final_project.project import random_x_y, oparator_select, calculate

def test_random_x_y():
    x, y = random_x_y()

    assert isinstance(x, int)
    assert isinstance(y, int)

    assert 1 <= x <= 100
    assert 1 <= y <= 100


def test_oparator_select():
    opa = oparator_select()
    assert opa in ['+', '-', '*', '//', '%']


# def test_calculate():
#     ...