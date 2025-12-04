import kata_bowling

def test_interface():
    assert isinstance(kata_bowling.score("X 45 4/ 32"), int)

def test_trivial():
    assert kata_bowling.score("45 72 11") == (4+5) + (7+2) + (1+1)

def test_spare():
    assert kata_bowling.score("45 4/ 32") == (4+5) + (4+6+3) + (3+2)

def test_strike():
    assert kata_bowling.score("X 45 32") == (10+4+5) + (4+5) + (3+2)

def test_two_spares():
    assert kata_bowling.score("45 4/ 3/ 22") == (4+5) + (4+6+3) + (3+7+2) + (2+2)

def test_two_strikes():
    assert kata_bowling.score("45 X X 71") == (4+5) + (10+10+7) + (10+7+1) + (7+1)

def test_three_strikes():
    assert kata_bowling.score("45 X X X 71") == (4+5) + (10+10+10) + (10+10+7) + (10+7+1) + (7+1)

def test_spare_strike():
    assert kata_bowling.score("4/ X 32") == (4+6+10) + (10+3+2) + (3+2)

def test_strike_spare():
    assert kata_bowling.score("X 4/ 32") == (10+4+6) + (4+6+3) + (3+2)

def test_final_spare():
    assert kata_bowling.score("32 7/7") == (3+2) + (7+3+7)

def test_final_spare_strike():
    assert kata_bowling.score("32 7/X") == (3+2) + (7+3+10)

def test_final_strike():
    assert kata_bowling.score("32 X45") == (3+2) + (10+4+5)

def test_final_strike_spare():
    assert kata_bowling.score("32 X4/") == (3+2) + (10+4+6)

def test_final_two_strikes():
    assert kata_bowling.score("32 XX4") == (3+2) + (10+10+4)

def test_final_three_strikes():
    assert kata_bowling.score("32 XXX") == (3+2) + (10+10+10)

def test_zeros():
    assert kata_bowling.score("-4 70") == (0+4) + (7+0)
