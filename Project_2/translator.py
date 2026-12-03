
from dictionary import PE_language_dic, language_dic_EP


def translator(word):

    word = word.strip()

    if not word:
        return "Please enter a word!"

    word_upper = word.upper()

    # English to Persian (whole keyboard keys)
    for key, value in language_dic_EP.items():
        if word.lower() == key.lower():
            return value

    # Persian to English 
    if word in PE_language_dic:
        return PE_language_dic[word]

    # English to Persian
    if all(letter in language_dic_EP for letter in word_upper):
        result = ""

        for letter in word_upper:
            result += language_dic_EP[letter]

        return result

    # Persian to English 
    if all(letter in PE_language_dic for letter in word):
        result = ""

        for letter in word:
            result += PE_language_dic[letter]

        return result

    return "The word was not found!!!"
