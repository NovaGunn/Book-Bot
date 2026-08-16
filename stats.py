def get_word_count(book_txt):
    word_count = book_txt.split()
    return len(word_count)


def make_dict(book_txt):
    characters = {}
    for chars in book_txt:
        chars = chars.lower()
        if chars in characters:
            characters[chars] = characters[chars] +1
        else: 
            characters[chars] = 1
    return characters

def sort_on(book_txt: tuple[str, int]):
     return book_txt[1]
    


def chars_dict_to_sorted_list(book_txt: dict[str, int]):
        count = []
        for key, value in book_txt.items():
            count.append((key, value))
        sort_list = sorted(count, reverse=True, key=sort_on)
        return sort_list


    

