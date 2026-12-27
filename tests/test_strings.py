import pytest


def test_print_strings(ev, capsys):
    ev.ev('"Hello  World!" . "" . "dup" . "001" .')
    assert capsys.readouterr().out == 'Hello  World!\n\ndup\n001\n'


def test_stack_words(ev):
    ev.ev('"One" 2 over dup depth')
    assert ev.pop().value == 4
    assert ev.pop().value == 'One'
    ev.ev('drop "Three" rot swap')
    assert [entry.value for entry in ev.stack] == [2, 'One', 'Three']


def test_variable(ev):
    ev.ev("var greeting")
    ev.ev('"Hello There" greeting ! greeting @')
    assert ev.pop().value == 'Hello There'


def test_string_round_trip(ev, tmp_path):
    from evaluator import Evaluator

    path = tmp_path / "strings"
    ev.ev('var text')
    ev.ev(r'"Say \"Hi\"" text !')
    ev.ev('const title "Two  Words"')
    ev.ev('define greet "Hi  there"')
    ev.ev(f'save {path}')
    loaded = Evaluator()
    loaded.ev(f'load {path}')
    loaded.ev("text @ title greet")
    assert [entry.value for entry in loaded.stack] == ['Say "Hi"', 'Two  Words', 'Hi  there']


def test_unterminated_literal(ev):
    with pytest.raises(RuntimeError, match="string"):
        ev.ev('"missing end')
    assert not ev.stack
