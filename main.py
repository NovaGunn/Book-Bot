from stats import get_word_count, make_dict, chars_dict_to_sorted_list
import sys

def get_boot_txt(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents



def print_report(book_path, word_count, sorted_chars):
    print("============= BOOKBOT =============")
    print(f"Analysing book found at {book_path}...")
    print("----------- Word Count -----------")
    print(f"Found {word_count} total words")
    print("------ Character Count --------")
    for char, count in sorted_chars:
        if char.isalpha():
            print(char +":", count)
            
    print("============ END =============")



print(sys.argv)
if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
  



def main():
    book_txt = get_boot_txt(sys.argv[1])
    word_count = get_word_count(book_txt)
    dictionary = make_dict(book_txt)
    sort_book = chars_dict_to_sorted_list(dictionary)
    print_report(sys.argv[1], word_count, sort_book)
    
   



main()




