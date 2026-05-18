import random

def random_chinese(length):
    return ''.join(chr(random.randint(0x4e00, 0x9fff)) for _ in range(length))

def random_ascii(length):
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    return ''.join(random.choice(chars) for _ in range(length))

def random_digits(length):
    return ''.join(random.choice('0123456789') for _ in range(length))

# ============================
#     暗语符号池（Occult）
# ============================

# 卢恩字母（Elder Futhark）
RUNE_SYMBOLS = list("ᚠᚢᚦᚨᚱᚲᚷᚹᚺᚾᛁᛃᛇᛈᛉᛊᛏᛒᛖᛗᛚᛜᛞᛟ")

# 盲文（Braille）
BRAILLE_SYMBOLS = [chr(0x2800 + i) for i in range(256)]  # 基础256个点阵

# 祭祀符号/神秘符号
OCCULT_SIGILS = [
    '☥','☦','✠','✡','✣','✦','✧','✶','✹','✺','✵','✴','✱','✲',
    '☯','☣','☡','⚚','⚕','⚝'
]

# 古文字（甲骨/金文风可显示字符）
ANCIENT_CHARS = [
    '𠘺','𡈼','𣅆','𣇄','𠤎','𡆥','𠙴','𣳼','𤉱','𣎳','𨥈','𩲈',
    '𠂤','𠂭','𠂢','𠂇','𠂊','𣄃'
]

def random_rune():
    return random.choice(RUNE_SYMBOLS)

def random_braille():
    return random.choice(BRAILLE_SYMBOLS)

def random_sigil():
    return random.choice(OCCULT_SIGILS)

def random_ancient():
    return random.choice(ANCIENT_CHARS)


# ============================
#     伪乱码符号池（Fake Garble）
# ============================

# 形似符号（可读但怪）
LOOKALIKE_CHARS = list("ɑЬϲԁеіјορѕхуΑΒΕΗΚΜΟΡЅТΧΥΖ")

def random_lookalike():
    return random.choice(LOOKALIKE_CHARS)

