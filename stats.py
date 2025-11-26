def get_num_words(text):
    words = text.split()
    total_words = len(words)
    return total_words

def count_chars(text):
    counts = {}
    for char in text.lower():
        if char not in counts:
            counts[char] = 0
        counts[char] += 1
    return counts


def sort_on(items):
    return items["num"]


def sorted_dict(counts):
    chars_list = []
    for k,v in counts.items():
        chars_list.append({"char": k, "num": v})
    chars_list.sort(reverse=True, key=sort_on)
    return chars_list