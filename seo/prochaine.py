#!/usr/bin/env python3
"""Quelle page ecrire aujourd'hui.

L'etat n'est pas stocke dans un fichier a part, qui finirait par mentir :
il est lu sur le disque. Une page existe ou n'existe pas. C'est la seule
source de verite qui ne puisse pas se desynchroniser.

   python3 seo/prochaine.py          la prochaine a creer
   python3 seo/prochaine.py --etat   l'avancement du plan
"""
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
SITE = os.path.join(RACINE, 'nazar-site')
PLAN = os.path.join(ICI, 'plan-pages.json')


def fichier(url):
    """Le chemin du fichier qui sert cette URL."""
    return os.path.join(SITE, url.strip('/') + '.html')


def existe(url):
    return os.path.exists(fichier(url))


def charge():
    with open(PLAN, encoding='utf-8') as f:
        p = json.load(f)
    return p['vague1'] + p['vague2']


def prochaine(pages):
    """La premiere du plan qui n'a pas encore de fichier.

    L'ordre du tableau est un ordre de priorite calcule. On ne le
    rearrange pas : on prend la premiere qui manque.
    """
    for d in pages:
        if not existe(d['url']):
            return d
    return None


def main():
    pages = charge()
    if '--etat' in sys.argv:
        faites = [d for d in pages if existe(d['url'])]
        print('plan      : %d pages' % len(pages))
        print('en ligne  : %d' % len(faites))
        print('restantes : %d' % (len(pages) - len(faites)))
        d = prochaine(pages)
        print('prochaine : %s' % (d['url'] if d else 'plan termine'))
        return
    d = prochaine(pages)
    if not d:
        print('PLAN TERMINE')
        return
    if '--json' in sys.argv:
        print(json.dumps(d, ensure_ascii=False, indent=1))
        return
    print('URL          : %s' % d['url'])
    print('fichier      : nazar-site/%s' % d['url'].strip('/') + '.html')
    print('famille      : %s   type : %s   intention : %s' % (d['famille'], d['type'], d['intention']))
    print('mot-cle      : %s   volume : %s   difficulte : %s' % (d['mot_cle'], d['volume'], d['difficulte'] or 'non calculee'))
    print('objectif     : %s' % d['objectif'])
    print('titre propose: %s' % d['titre'])
    print('H1 propose   : %s' % d['h1'])
    print()
    print('H2 du plan :')
    for x in d['plan']:
        print('   - %s' % x)
    print()
    print('questions Google, a reprendre mot pour mot :')
    for x in d['questions']:
        print('   - %s' % x)
    print()
    print('requetes a couvrir :', ', '.join(d['requetes']))
    print('liens internes     :', ', '.join(d['liens']))
    print('haut de page       :', d['concurrents'])
    print()
    print('contraintes SERP :')
    print('   ' + (d['serp'] or 'aucune').replace('\n', '\n   '))


if __name__ == '__main__':
    main()
