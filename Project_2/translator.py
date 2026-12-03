
'''The dictionary module was imported so we can translate the entry using our dictionary here.'''

from dictionary import PE_language_dic, language_dic_EP


def translator(word):

    word = word.strip()

# some letters had to be converted to their Persian equivalents!
#  My keyboard is Arabic because Arabic and Persian share many similar letters while they have different unicodes in python and this was leading to an error!


    word = word.strip()

    word = word.replace("ي", "ی")
    word = word.replace("ك", "ک")

    if not word:
        return "Please enter a word!"


    word_upper = word.upper()

    # We first check if the word or character is in our dictionary:
    # English to Persian
    for key, value in language_dic_EP.items():
        if word.lower() == key.lower():
            return value

    # We first check if the word or character is in our dictionary:
    # Persian to English 
    if word in PE_language_dic:
        return PE_language_dic[word]

    # Here we check if the person forgot to change the language of keyboard and wrote their word in their language with english keyboard or the opposite!
    # English to Persian
    if all(letter in language_dic_EP for letter in word_upper):
        result = ""

        for letter in word_upper:
            result += language_dic_EP[letter]

        return result
    
    # Here we check if the person forgot to change the language of keyboard and wrote their word in their language with english keyboard or the opposite!
    # Persian to English 
    if all(letter in PE_language_dic for letter in word):
        result = ""

        for letter in word:
            result += PE_language_dic[letter]

        return result

    return "The word was not found!!!"
