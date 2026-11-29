"""छन्दोगणित — वर्णप्रस्तार, नष्ट, उद्दिष्ट, लगक्रिया, सङ्ख्या, अध्वयोग.

Piṅgala 8.2–9 and Kedara's वृत्तरत्नाकर 6.1–9. G denotes गुरु and L
लघु; leftmost place changes first, all-G row is numbered ONE. These are
symbolic metre patterns, not a Sanskrit syllable scanner. Rank uses
successive doubling of weights; unrank uses the even/odd halving rule.
Enumeration is lazy and follows the explicit row construction of 6.2–3.
The lagakriya implementation counts patterns by number of L syllables
using accumulated adjacent counts, a derived implementation, not a
claim about the exact historical table layout.
"""

def pattern_count(n):
    """Double one once per place (including the empty-pattern extension)."""
    if type(n) is not int or n<0: raise ValueError('nonnegative length required')
    total=1
    for _ in range(n): total*=2
    return total

def uddishta(pattern):
    """One-based row number from L positions; first weight is one."""
    row,weight=1,1
    for ch in pattern:
        if ch not in ('G','L'): raise ValueError('pattern must contain G/L')
        if ch=='L': row+=weight
        weight*=2
    return row

def nashta(n,row):
    """Recover pattern: even → L/halve; odd → G/add one then halve."""
    if type(row) is not int or not 1<=row<=pattern_count(n):
        raise ValueError('row outside one-based prastara')
    result=[]
    for _ in range(n):
        if row%2==0: result.append('L'); row//=2
        else: result.append('G'); row=(row+1)//2
    return ''.join(result)

def prastara(n):
    """Enumerate rows: change first G to L and restore preceding places to G."""
    pattern_count(n); row=['G']*n
    while True:
        yield ''.join(row)
        try: i=row.index('G')
        except ValueError: return
        row[:i]=['G']*i; row[i]='L'

def lagakriya(n):
    """Counts for zero to n L places by adjoining G or L to shorter rows."""
    pattern_count(n); row=[1]
    for _ in range(n):
        row=[a+b for a,b in zip([0]+row,row+[0])]
    return tuple(row)

def adhvayoga(n):
    """Numerical span from VR 6.9; physical spacing not modeled."""
    return 2*pattern_count(n)-1
