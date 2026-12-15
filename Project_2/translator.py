
'''The dictionary module was imported so we can translate the entry using our dictionary here.'''

from dictionary import PE_language_dic, language_dic_EP


def translator(word):

    word = word.strip()

# some letters had to be converted to their Persian equivalents!
#My keyboard is Arabic because Arabic and Persian share many similar letters while they have different unicodes in python and this was leading to an error!
    word = word.replace("ي", "ی")
    word = word.replace("ك", "ک")

    if not word:
        return "Please enter a word!"


    word_upper = word.upper()

    # We first check if the word or character is in our dictionary:
    # English to Persian
    for key, value in language_dic_EP.items():
        if word.upper() == key.upper():
            return value

    # Persian to English 
    if word in PE_language_dic:
        return PE_language_dic[word]

    # English to Persian
    # This command goes through the word letter by letter and Checks if the letter is in our dictionary.
    if all(letter in language_dic_EP for letter in word_upper):
        result = ""
        # We make an empty string and we build the translated word letter by letter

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
