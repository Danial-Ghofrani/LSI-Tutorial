"""defined the English to Persian and Persian to English fictionary."""

language_dic_EP = {
    'Del': 'حذف',
    'Ins': 'درج',
    'Backspace': 'پاک کردن',
    'Space': 'فاصله',
    'Home': 'خانه',
    'Caps Lock': 'قفل حروف',
    'Shift': 'شیفت',
    'Ctrl': 'کنترل',
    'Fn': 'عملکرد',
    'Tab': 'تب',
    'Windows': 'ویندوز',
    'Esc': 'خروج',
    'Alt': 'آلت',
    'Pg up': 'صفحه بالا',
    'Pg dn': 'صفحه پایین',
    'End' : "پایان",
    'Prt Scr': 'چاپ صفحه',
    'Pause': 'مکث',
    'Break': 'توقف',
    'A': 'ش',
    'B': 'ذ',
    'C': 'ز',
    'D': 'ی',
    'E': 'ث',
    'F': 'ب',
    'G': 'ل',
    'H': 'ا',
    'I': 'ه',
    'J': 'ت',
    'K': 'ن',
    'L': 'م',
    'M': 'ئ',
    'N': 'د',
    'O': 'خ',
    'P': 'ح',
    'Q': 'ض',
    'R': 'ق',
    'S': 'س',
    'T': 'ف',
    'U': 'ع',
    'V': 'ر',
    'W': 'ص',
    'X': 'ط',
    'Y': 'غ',
    'Z': 'ظ'
}


# making Persian words the keys and their English translations the values.

PE_language_dic = {}

for key, value in language_dic_EP.items():
    PE_language_dic[value] = key