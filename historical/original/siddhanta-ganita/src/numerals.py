"""Decode the limited अक्षरसङ्ख्या notation used in AB Gītikāpāda 12.

AB 1.2 assigns consonant values and vowel multipliers. The particular
24-word sequence in AB1/AB2C needs only the inherent vowel अ (1) and
इ (100). This is NOT a general Sanskrit numeral or भूतसङ्ख्या parser.
Consonants joined by virāma are summed before applying the vowel factor.
The alternative verse-10 witness is deliberately not normalized into this
profile. See the Sanskrit dossier §§5.4–5.5 and source registry.
"""
CONSONANTS = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभम', range(1, 26)))
CONSONANTS.update(zip('यरलवशषसह', range(30, 101, 10)))
AB_WORDS = tuple('मखि भखि फखि धखि णखि ञखि ङखि हस्झ स्ककि किष्ग श्घकि किघ्व घ्लकि किग्र हक्य धकि किच स्ग झश ङ्व क्ल प्त फ छ'.split())


def decode_ab_word(word: str) -> int:
    """Decode one supported letter-numeral; reject other vowels/characters.

    Example: मखि = 25 + 2×100 = 225; हस्झ = 100+90+9 = 199.
    A virāma links a consonant to the next member of the same cluster.
    The next ordinary consonant without such a link begins a new syllable.
    This implementation supports exactly the notation required by the
    selected witness, not every orthographic convention in Aryabhata.
    """
    if not isinstance(word, str) or not word:
        raise ValueError('expected a nonempty numeral word')
    total, i = 0, 0
    while i < len(word):
        if word[i] not in CONSONANTS:
            raise ValueError(f'unsupported numeral character: {word[i]!r}')
        group = CONSONANTS[word[i]]
        i += 1
        while i < len(word) and word[i] == '्':
            i += 1
            if i == len(word) or word[i] not in CONSONANTS:
                raise ValueError('virama must precede a supported consonant')
            group += CONSONANTS[word[i]]
            i += 1
        if i < len(word) and word[i] == 'ि':
            group *= 100
            i += 1
        total += group
    return total
