from enum import Enum
from word_list import words
from valid_wordles import valid_daily_words
from common import Color
from converter import convert_pattern


import re


class wordle_pattern:
    def __init__(self, hints: list[Color]):
        self.hints = hints
        self.columns = None

    def generate_pattern(self, candidate: str) -> re.Pattern:
        self.columns = [column_pattern() for _ in range(5)]
        yellow_swap_candidates = []
        for i, color in enumerate(self.hints):
            letter = candidate[i]
            if color == Color.Green:
                self.columns[i].add_whitelist(letter)
            elif color == Color.Yellow:
                self.columns[i].add_blacklist(letter)
                yellow_swap_candidates.append((letter, i))
            else:
                pass
        for (swap_letter, swap_index) in yellow_swap_candidates:
            total_gray = [hint for hint in self.hints if hint == Color.Gray]
            total_yellow = [
                hint for hint in self.hints if hint == Color.Yellow]
            for i, column in enumerate(self.hints):
                if total_gray == 1 and total_yellow == 1:
                    if column == Color.Gray:
                        column.add_whitelist(swap_candidate[0])
                elif total_gray == 0 and total_yellow == 2:
                    if column == Color.Yellow and swap_index != i:
                        column.add_whitelist(swap_letter)
        return f'{"".join([column.__str__() for column in self.columns])}'


class column_pattern:
    def __init__(self):
        self.blacklist = set()
        self.whitelist = set()

    def add_blacklist(self, letter: str):
        self.blacklist.add(letter)

    def add_whitelist(self, letter: str):
        self.whitelist.add(letter)

    def __str__(self) -> str:
        if len(self.whitelist) == 1:
            return f'{next(iter(self.whitelist))}'
        elif len(self.blacklist) > 0:
            return f'[^{"".join(self.blacklist)}]'
        elif len(self.whitelist) > 0:
            return f'[{"".join(self.whitelist)}]'
        else:
            return r'\w'


def words_that_match_pattern(guess_result: list[Color], potential_candidates: set[str] = valid_daily_words) -> set[str]:
    valid_guess_set = set(words)
    candidates = set()

    word_pattern_base = wordle_pattern(guess_result)

    for i, daily_word in enumerate(potential_candidates):

        pattern_string = word_pattern_base.generate_pattern(daily_word)

        pattern = re.compile(pattern_string)

        for valid_guess in valid_guess_set:
            if valid_guess == daily_word:
                # must be a different word
                continue
            elif pattern.match(valid_guess):
                candidates.add(daily_word)
                break
    return candidates


def main():
    guesses = convert_pattern([
        ' GGGG',
        ' G  G',
        'GGG G',
        ' GG G',
    ])

    current_candidates = None
    for guess in guesses:
        if current_candidates is not None:
            current_candidates &= words_that_match_pattern(guess, current_candidates)
        else:
            current_candidates = words_that_match_pattern(guess)

    for candidate in current_candidates:
        print(candidate)


if __name__ == "__main__":
    main()
