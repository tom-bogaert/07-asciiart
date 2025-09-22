"""Module pour l'encodage de chaînes de caractères selon un algorithme de type"""


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    if not s:
        return []
    l = []
    prev = s[0]
    count = 1
    for c in s[1:]:
        if c == prev:
            count += 1
        else:
            l.append((prev, count))
            prev = c
            count = 1
    l.append((prev, count))
    return l


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument
     selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    count = 1
    while count < len(s) and s[count] == s[0]:
        count += 1
    return [(s[0], count)] + artcode_r(s[count:])

#### Fonction principale


def main():
    """fonction principale de test"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
