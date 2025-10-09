import sys

if(len(sys.argv) < 2):
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

from stats import turn_to_list
from stats import get_num_count
from stats import get_freq_char





path_to_file = sys.argv[1]

def main():
    freq_count = get_freq_char()
    freq_main = turn_to_list(freq_count)
    num_count = get_num_count()
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file} ...")
    print("----------- Word Count ----------")
    print(f"Found {num_count} total words")
    print("--------- Character Count -------")
    #print(f"{freq_main}")
    for item in freq_main:
        if item["char"].isalpha() == True:
            print(f"{item['char']}: {item['num']}")


main()