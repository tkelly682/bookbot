from stats import get_num_words
from stats import count_chars
from stats import sorted_dict
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    content = get_book_text(book_path)
    total_words = get_num_words(content)
    total_chars = count_chars(content)
    sorted_chars = sorted_dict(total_chars)
    print(
        f"============ BOOKBOT ============\n"
        f"Analyzing book found at {sys.argv[1]}\n"
        "----------- Word Count ----------\n"
        f"Found {total_words} total words\n"
        "--------- Character Count -------"
    )
    for entry in sorted_chars:
        if entry["char"].isalpha():
            print(f"{entry["char"]}: {entry["num"]}")
    print("============= END ===============")


main()

