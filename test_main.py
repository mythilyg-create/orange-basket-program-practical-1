
from main import Orange, Basket


def test_orange_constructor():
    orange = Orange("Red", 150)

    assert orange.color == "Red"
    assert orange.weight == 150


def test_basket_constructor():
    basket = Basket()

    assert basket.oranges == []


def test_add_orange():
    basket = Basket()
    orange = Orange("Red", 150)

    basket.add_orange(orange)

    assert len(basket.oranges) == 1
    assert basket.oranges[0] == orange


def test_add_multiple_oranges():
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.add_orange(Orange("Green", 120))
    basket.add_orange(Orange("Orange", 180))

    assert len(basket.oranges) == 3


def test_orange_display(capsys):
    orange = Orange("Red", 150)

    orange.display()

    output = capsys.readouterr().out

    assert "Orange Color: Red" in output
    assert "Orange Weight: 150 grams" in output


def test_display_basket(capsys):
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.display_basket()

    output = capsys.readouterr().out

    assert "Basket Contents:" in output
    assert "Orange Color: Red" in output


def test_total_weight(capsys):
    basket = Basket()

    basket.add_orange(Orange("Red", 150))
    basket.add_orange(Orange("Green", 120))
    basket.add_orange(Orange("Orange", 180))

    basket.total_weight()

    output = capsys.readouterr().out

    assert "Total Weight: 450 grams" in output


def test_empty_basket_weight(capsys):
    basket = Basket()

    basket.total_weight()

    output = capsys.readouterr().out

    assert "Total Weight: 0 grams" in output
