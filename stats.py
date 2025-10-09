import sys
path_to_file = sys.argv[1]


def get_book_text(path_to_file : str) -> str:
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def get_num_count() -> int:
    text = get_book_text(path_to_file)
    text_new = text.split()
    num_count = len(text_new)
    return num_count


def get_freq_char() -> dict:
    res = get_book_text( path_to_file).lower()
    res_arr = list(res)
    freq = {}

    for ch in res_arr:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    
    return freq

def turn_to_list( freq_char : dict ) -> list:
    res = []
    for ch,n in freq_char.items():
        item = { "char" : ch , "num" : n}
        res.append(item)

    def sort_on(items):
        return items["num"]
    
    res.sort(reverse=True, key=sort_on)

    return res


    
