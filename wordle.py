from enum import Enum
from collections import Counter
from word_list import words
from valid_wordles import valid_daily_words
from common import Color
from converter import convert_pattern


def simulate_pattern(candidate: str, guess: str) -> list[Color]:
    pattern = [Color.Gray] * len(guess)
    letter_counts = Counter(candidate)
    
    # First pass: mark all green (correct position)
    for i, letter in enumerate(guess):
        if letter == candidate[i]:
            pattern[i] = Color.Green
            letter_counts[letter] -= 1
    
    # Second pass: mark yellows (wrong position but exists)
    for i, letter in enumerate(guess):
        if pattern[i] == Color.Gray and letter_counts[letter] > 0:
            pattern[i] = Color.Yellow
            letter_counts[letter] -= 1
    
    return pattern


def test_candidate_words(hints: list[list[Color]]) -> list[str]:
    candidates = []
    for valid_wordle in valid_daily_words:
        if is_candidate_word(valid_wordle, hints):
            candidates.append(valid_wordle)
    return candidates


def is_candidate_word(candidate: str, hints: list[list[Color]]) -> bool:
    for hint in hints:
        for valid_guess in words:
            if valid_guess == candidate:
                continue
            elif simulate_pattern(candidate, valid_guess) == hint:
                break
        else:
            return False
    return True

def guess_game(wordle_candidates: list[str], guesses: list[list[Color]]):
    for candidate in wordle_candidates:
        print('================================')
        print(candidate)
        print('--------------------------------')
        for guess in guesses:
            for word in valid_daily_words:
                if word != candidate and simulate_pattern(candidate, word) == guess:
                    print(word, end=', ')
            print('\n--------------------------------')

def main():
    
    guesses = convert_pattern([
        '__Y__',
        '_Y_GG',
        '___YY',
        'YG__G',
        '_Y_G_',
        '_Y__Y',
        '___G_',
        '_YYG_',
        '__G_Y',
        'G_GY_',
        'GGG__',
        '__Y_Y',
        'GYYYY',
        '___YY',
        'YY_Y_',
        'GYY_Y',
        'GYYY_',
        '__Y__'
        'Y___Y',
        '_YYY_',
        'YG__Y',
        'YGYG_',
        '_YY__',
        '_G___',
        '_YYY_',
        'YGYG_',
    ])

    current_candidates = test_candidate_words(guesses)

    for candidate in current_candidates:
        print(candidate)
    print(f"Total candidates: {len(current_candidates)}")   

if __name__ == "__main__":
    main()
