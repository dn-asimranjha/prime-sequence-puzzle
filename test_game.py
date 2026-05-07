import pytest
from game import PrimeGame

def test_initial_state():
    game = PrimeGame()
    assert game.success_streak == 0
    assert game.attempts_remaining == 3
    assert game.is_active() == True

def test_select_next_prime_correctly_increments_streak():
    game = PrimeGame()
    game.play(3)
    assert game.success_streak == 1
    assert game.attempts_remaining == 3

def test_skipping_three_primes_deducts_attempt_and_resets_streak():
    game = PrimeGame()
    game.play(3) # streak = 1
    # from 3, primes are 5, 7, 11, 13.
    # next primes: 5, 7, 11, 13
    # skipping 3 primes means skipping 5, 7, 11 and picking 13.
    game.play(13)
    assert game.success_streak == 0
    assert game.attempts_remaining == 2

def test_success_streak_does_not_increment_for_non_prime():
    game = PrimeGame()
    game.play(4)
    assert game.success_streak == 0
    assert game.attempts_remaining == 2

def test_session_ends_after_third_invalid_attempt():
    game = PrimeGame()
    game.play(4) # invalid 1
    game.play(4) # invalid 2
    game.play(4) # invalid 3
    assert game.attempts_remaining == 0
    assert game.is_active() == False
    
    # Session shouldn't continue
    game.play(3) 
    assert game.success_streak == 0
    assert game.attempts_remaining == 0

def test_session_done_when_streak_reaches_5():
    game = PrimeGame()
    game.play(3) # 1
    game.play(5) # 2
    game.play(7) # 3
    game.play(11) # 4
    game.play(13) # 5
    assert game.success_streak == 5
    assert game.is_active() == False
    
    # Should not continue
    game.play(17)
    assert game.success_streak == 5
