from enum import Enum
from word_list import words
from valid_wordles import valid_daily_words
import re

class Color(Enum):
    Green = 1
    Yellow = 2
    Gray = 3


def words_that_match_pattern(guess_result: list[Color]) -> set[str]:
    valid_daily_word_set = set(valid_daily_words)
    valid_guess_set = set(words)
    candidates = set()
    
    total = len(valid_daily_words)
    
    tenth = total // 10
    
    for i, daily_word in enumerate(valid_daily_words):
        if i % tenth == 0:
            print(f"{(i / total) * 100:.0f}% completed")
        pattern_string = ''
        for i, letter in enumerate(daily_word):
            if guess_result[i] == Color.Green:
                pattern_string += letter
            else:
                pattern_string += f'[^{letter}]'
        pattern = re.compile(pattern_string)
        # if the daily word pattern can be made with a valid guess
        for valid_guess in valid_guess_set:
            # this requires the valid guess to be different from the daily word
            if valid_guess == daily_word:
                continue
            if pattern.match(valid_guess):
                candidates.add(daily_word)
                break
    return candidates

def no_sword_test():
    # test
    candidates = words_that_match_pattern([Color.Green, Color.Gray, Color.Green, Color.Green, Color.Green])
    assert('sword' not in candidates)
    
def print_to_file(current_candidates: set[str]):
    with open('current_candidates.txt', 'w') as f:
        for candidate in current_candidates:
            f.write(candidate + '\n')

def main():
    guesses = [
        [Color.Green, Color.Gray, Color.Green, Color.Green, Color.Green],
        [Color.Gray, Color.Green, Color.Green, Color.Gray, Color.Green],
        [Color.Gray, Color.Green, Color.Green, Color.Green, Color.Green],
        [Color.Green, Color.Gray, Color.Green, Color.Green, Color.Green],
        [Color.Green, Color.Green, Color.Gray, Color.Green, Color.Green],
        [Color.Green, Color.Green, Color.Gray, Color.Gray, Color.Green],
        [Color.Green, Color.Green, Color.Gray, Color.Gray, Color.Gray],
        [Color.Gray, Color.Green, Color.Gray, Color.Green, Color.Green],
    ]
    current_candidates = None
    for guess in guesses:
        candidates = set(words_that_match_pattern(guess))
        if current_candidates is None:
            current_candidates = candidates
        else:
            current_candidates = current_candidates & candidates
                        
    # now decide the best guesses based on the current candidates

main()
