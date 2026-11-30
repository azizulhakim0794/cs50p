from week8.jar import Jar


def test_init():
    jar = Jar(capacity=15)
    jar.deposit(5)
    assert jar.size == 5

def test_str():
    jar = Jar()
    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪"

def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5

def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size == 3

def test_capacity():
    jar = Jar()
    assert jar.capacity == 12
