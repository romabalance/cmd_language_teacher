import csv
import random


def get_words_list_by_language(
    dictionary_filepath: str
) -> dict[str, list[str]]:
    with open(dictionary_filepath, 'r') as file:
        data = csv.DictReader(file)
        languages = data.fieldnames
        words_list_by_language: dict[str, list[str]] = {l: [] for l in languages}
        for row in data:
            for language in languages:
                words_list_by_language[language].append(
                    row[language]
                )
    return words_list_by_language

def get_words_str_as_line_with_sticks(words: list[str]) -> str:
    return f"{' | '.join(words)}\n"

words_list_by_language = get_words_list_by_language(dictionary_filepath='dictionary.csv')

stop_word = 'exit'

if __name__ == "__main__":
    # shuffle indexes
    words_num = len(words_list_by_language[list(words_list_by_language.keys())[0]])
    indexes = list(range(words_num))
    random.shuffle(indexes)
    # iterate over words
    print(f'START program, type "{stop_word}" to stop')
    print()
    for i in indexes:
        print(get_words_str_as_line_with_sticks(
            [words_list_by_language[l][i] for l in words_list_by_language]
        ))
        output = input()
        if output == stop_word:
            break

