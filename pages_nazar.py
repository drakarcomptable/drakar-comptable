# -*- coding: utf-8 -*-
"""Contenu des pages du site NAZAR.

Ce fichier ne contient que du texte et sa structure. La fabrication des
pages est dans gen_pages.py, qui l'importe. Separer les deux evite qu'une
correction de style oblige a relire mille lignes de contenu, et inversement.

Regles d'ecriture, valables partout ici :
  - la reponse d'une section tient dans les deux premieres phrases qui
    suivent son titre, c'est la forme que les moteurs generatifs extraient
  - aucun chiffre invente, aucun nom de client
  - aucun tiret cadratin
  - chaque page vise UNE intention, pour ne pas se cannibaliser avec les
    autres : agence, consultant, methode, plateforme, audit
"""

RDV = '/audit-gratuit'

# --------------------------------------------------------------------------
# Bloc de contact des pages de ville. Volontairement IDENTIQUE partout, et
# sans nom de ville : une phrase ou seul le nom de la ville change serait
# une variante maquillee, que Google detecte. Un bloc generique assume, non.
# Moins de 100 mots, comme le demande le brief de production.
# --------------------------------------------------------------------------
# Les trois gestes de methode qui ne varient PAS d'une ville a l'autre.
# Les faire varier artificiellement serait la variante maquillee que le brief
# interdit. Chaque page de ville ajoute DEVANT sa propre puce locale, tiree de
# son releve : c'est elle qui porte la specificite, pas ces trois-la.
METHODE_VILLE = [
 '<b>Relever avant de produire.</b> Les questions que posent vos acheteurs, '
 'qui est nommé dans les réponses, et où vous êtes absent. Sur Google comme '
 'dans les moteurs génératifs.',
 '<b>Réparer la base technique.</b> Indexation, vitesse, structure, accès des '
 'robots. Peu visible, très rentable, et condition de tout le reste.',
 '<b>Écrire pour une question entière.</b> Une page, une intention. Deux pages '
 'qui visent la même question se neutralisent.']

CONTACT_VILLE = {
 'note': 'Nous joindre',
 'h2': 'Parler à un consultant',
 'tete': 'Nos locaux sont au 10 rue de Penthièvre, à Paris. Nous travaillons '
         'partout en France à distance, avec des déplacements quand le projet '
         'le demande. Nous n’ouvrons pas de bureau de domiciliation ailleurs, '
         'et nous préférons l’écrire.',
 'corps': ['Appelez-nous au 07 43 39 25 74, ou demandez l’audit gratuit. Il se '
           'fait devant vous, en visioconférence : nous posons les questions '
           'de vos acheteurs aux moteurs, nous relevons qui est nommé, et vous '
           'repartez avec le relevé. Neuf minutes. Le détail est sur la page '
           '<a href="/audit-geo">audit GEO</a>.']}

# --------------------------------------------------------------------------
# Blocs reutilises, pour que la meme idee ne soit pas reecrite differemment
# d'une page a l'autre.
# --------------------------------------------------------------------------

ENJEUX = {
 'note': 'Enjeux',
 'sombre': True,
 'h2': 'Pourquoi la visibilité dans les IA change la donne',
 'tete': 'Parce qu’une réponse générée ne propose pas dix résultats, mais deux '
         'ou trois noms. Être absent de cette réponse, ce n’est pas être mal '
         'classé : c’est ne pas exister pour la personne qui pose la question.',
 'corps': [
   'Un moteur de recherche classique laisse le choix. Il affiche une liste, '
   'l’acheteur compare, et même un dixième résultat reste visible. Un moteur '
   'génératif ne fonctionne pas ainsi : il tranche. Il rédige une réponse, '
   'nomme quelques acteurs, et les autres n’apparaissent nulle part. Il n’y a '
   'ni deuxième page, ni dixième place.',
   'Or c’est là que démarre désormais une partie des recherches d’achat, en '
   'B2B comme en B2C. La phase pendant laquelle un acheteur se renseigne, '
   'compare et construit sa liste courte se déplace vers les assistants. Ce '
   'qui s’y dit de vous précède votre premier contact commercial.'],
 'pts': [
   '<b>Un prospect déjà convaincu.</b> Quelqu’un qui vous contacte après '
   'qu’une IA vous a nommé n’arrive pas pour comparer : la comparaison a eu '
   'lieu avant, et vous l’avez gagnée.',
   '<b>Un cycle de décision raccourci.</b> Le modèle a fait le travail de tri '
   'que votre prospect aurait mis des heures à faire. Il arrive plus loin '
   'dans sa réflexion, avec moins d’objections à lever.',
   '<b>Une préférence de marque qui se construit.</b> Être cité, c’est entrer '
   'dans la liste courte. Et les acteurs que les modèles nomment aujourd’hui '
   'deviennent les références de demain, parce que les modèles apprennent '
   'aussi de ce qui se publie sur eux.',
   '<b>Un terrain que vos concurrents occupent déjà.</b> Chaque question '
   'posée sans que vous soyez cité est une question où un concurrent l’est à '
   'votre place, tous les jours, sans que personne ne vous prévienne.',
   '<b>Un coût qui ne se paie pas au clic.</b> Une citation ne s’achète pas '
   'aux enchères. Le travail se fait une fois, et continue de produire '
   'ensuite sans budget média adossé.']}


def voisins(*slugs):
    """Maillage interne : chaque page pointe vers ses voisines utiles."""
    c = {
      'audit-geo': ('/audit-geo', 'Audit GEO gratuit',
                    'Le relevé de ce que les IA répondent sur votre marché.'),
      'agence-geo': ('/agence-geo', 'Agence GEO',
                     'Ce que fait une agence GEO, et comment en choisir une.'),
      'consultant-geo': ('/consultant-geo', 'Consultant GEO',
                         'Le métier, ses livrables, et quand y faire appel.'),
      'referencement-ia': ('/referencement-ia', 'Référencement IA',
                           'La méthode : comment un modèle choisit ses sources.'),
      'referencement-chatgpt': ('/referencement-chatgpt', 'Référencement ChatGPT',
                                'Comment ChatGPT sélectionne ce qu’il cite.'),
      'accueil': ('/', 'NAZAR, agence SEO et GEO',
                  'Qui nous sommes, ce que nous faisons et pour qui.'),
      'ai-mode': ('/blog/ai-mode', 'AI Mode de Google',
                  'Le mode IA de Google, et comment y être cité.'),
      'ai-overview': ('/blog/ai-overview', 'Aperçu IA de Google',
                      'L’encadré au-dessus des résultats, et comment y entrer.'),
      'agence-seo': ('/agence-seo', 'Agence SEO',
                     'Le référencement Google, et ce qu’une agence y fait.'),
      'agence-seo-paris': ('/agence-seo/paris', 'Agence SEO à Paris',
                           'Le marché parisien, relevé, et qui y est cité.'),
      'agence-seo-bordeaux': ('/agence-seo/bordeaux', 'Agence SEO à Bordeaux',
                              'Un marché bien plus ouvert que Paris, relevé.'),
      'agence-seo-lyon': ('/agence-seo/lyon', 'Consultant SEO à Lyon',
                          'Un marché de personnes, pas d’agences. Relevé.'),
      'agence-seo-lille': ('/agence-seo/lille', 'Consultant SEO à Lille',
                           'Le marché le plus atomisé des quatre relevés.'),
      'agence-seo-nantes': ('/agence-seo/nantes', 'Consultant SEO à Nantes',
                           'Le marché où le GEO est le plus revendiqué.'),
      'agence-seo-toulouse': ('/agence-seo/toulouse', 'Agence SEO à Toulouse',
                             'Google y cite ses propres fiches d’établissement.'),
      'agence-seo-montpellier': ('/agence-seo/montpellier',
                                'Agence SEO à Montpellier',
                                'Deux villes sur dix, relevé à l’appui.'),
      'formation-geo': ('/formation-geo', 'Formation GEO',
                        'Former vos équipes au référencement dans les IA.'),
      'geo-vs-seo': ('/blog/geo-vs-seo', 'GEO et SEO',
                     'Ce qui sépare les deux, et pourquoi il faut les deux.'),
      'llms-txt': ('/blog/llms-txt', 'llms.txt',
                   'Le fichier destiné aux modèles, et ce qu’il change.'),
      'agence-seo-wordpress': ('/agence-seo-wordpress',
                              'Agence SEO WordPress',
                              'Ce que les extensions font, et ce qu’elles ne font pas.'),
      'agence-seo-local': ('/agence-seo-local', 'Agence SEO local',
                          'Le bloc local : trois places, et ce qu’elles coûtent.'),
    }
    return [c[s] for s in slugs]


PAGES = [

# --------------------------------------------------------------------------
{
 'slug': 'audit-geo',
 'maj': '2026-12-22',
 'cible': {'mot': 'audit geo', 'volume': 320, 'kd': '0',
           'notes': 'audit geo gratuit (50), audit seo ia'},
 'fil': 'Audit GEO',
 'titre': 'Audit GEO gratuit : ce que les IA disent de vous | NAZAR',
 'desc': 'Audit GEO gratuit en 9 minutes : le relevé de ce que ChatGPT, '
         'Perplexity et Gemini répondent sur votre marché, et des '
         'concurrents qu’ils citent à votre place.',
 'kick': 'Gratuit, 9 minutes',
 'h1': 'Ce que les IA répondent déjà sur votre marché',
 'chapo': 'Un audit GEO mesure votre présence dans les réponses des moteurs '
          'génératifs. NAZAR le réalise gratuitement, en direct, et vous '
          'repartez avec le relevé et la feuille de route.',
 'bouton': 'Réserver mon audit',
 'prio': '0.9',
 'llms': 'Audit GEO gratuit : relevé de ce que les moteurs génératifs '
         'répondent sur votre marché, concurrents cités, sources reprises.',
 'service': 'Audit GEO',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce qu’un audit GEO ?',
    'tete': 'Un audit GEO est le relevé de ce que les moteurs génératifs '
            'répondent aujourd’hui aux questions d’achat de votre secteur. '
            'Il identifie si votre entreprise est citée, qui l’est à votre '
            'place, et sur quelles sources le modèle s’appuie pour le dire.',
    'corps': [
      'Le GEO, pour <i>generative engine optimization</i>, désigne le travail '
      'de visibilité dans les réponses de ChatGPT, Perplexity, Gemini, Claude, '
      'Copilot et dans les AI Overviews de Google. L’audit en est le point de '
      'départ : avant de chercher à être cité, il faut savoir ce qui est dit.',
      'La différence avec un audit de référencement classique tient à l’objet '
      'mesuré. Un audit SEO regarde des positions dans une liste de liens. Un '
      'audit GEO regarde un texte rédigé, où deux ou trois acteurs sont nommés '
      'et les autres absents.']},

   {'note': 'Comparaison',
    'h2': 'Outil automatique ou consultant : lequel vous faut-il ?',
    'tete': 'Un outil vous donne un score en trente secondes, gratuitement, '
            'et c’est très bien pour savoir où vous en êtes. Un consultant '
            'devient utile quand la question devient quoi faire de ce score, '
            'et surtout pour regarder ce qu’un outil ne regarde pas : ce que '
            'les moteurs lisent sur vous ailleurs que sur votre site.',
    'tableau': {
      'entetes': ['', 'Outil automatique', 'Audit NAZAR'],
      'lignes': [
        ['Délai', 'Trente secondes', 'Un créneau de trente minutes'],
        ['Prix', 'Gratuit', 'Gratuit'],
        ['Ce qui est analysé', 'Votre site',
         'Votre site, et les sources tierces que les modèles consultent'],
        ['Les questions posées', 'Une liste type, la même pour tous',
         'Les questions que posent vos acheteurs'],
        ['Ce que vous obtenez', 'Un score et des recommandations générales',
         'Le relevé, les concurrents cités nommément, et la marche à suivre'],
        ['Qui interprète', 'Vous', 'Un consultant, en direct, devant vous']]},
    'fin': [
      'Si vous cherchez seulement un chiffre pour situer votre site, prenez '
      'un outil : il en existe de bons et ils ne coûtent rien. Nous le disons '
      'd’autant plus volontiers que la plupart s’arrêtent là où le travail '
      'commence.']},

   ENJEUX,

   {'note': 'Contenu',
    'h2': 'Que contient l’audit NAZAR ?',
    'tete': 'Quatre éléments, remis à l’issue de l’échange.',
    'pts': [
      '<b>Le relevé des réponses.</b> Ce que les principaux moteurs répondent '
      'aujourd’hui aux questions d’achat de votre marché.',
      '<b>Les concurrents cités à votre place.</b> Nommément, avec la fréquence '
      'à laquelle chacun revient.',
      '<b>Les sources reprises.</b> Les pages sur lesquelles le modèle s’appuie '
      'pour parler de votre secteur. C’est là que se joue l’essentiel du travail.',
      '<b>Une estimation chiffrée.</b> Ce que représente, pour votre activité, '
      'le fait d’être absent de ces réponses.']},

   {'note': 'Déroulé',
    'h2': 'Comment se passe l’audit ?',
    'tete': 'En visioconférence, avec un consultant, sans préparation de votre '
            'côté.',
    'ol': [
      'Vous choisissez un créneau. Le rendez-vous dure trente minutes, '
      'l’audit lui-même en prend neuf : le reste est là pour vos questions.',
      'Le consultant interroge les moteurs en direct, devant vous, sur les '
      'questions que posent vos acheteurs.',
      'Vous repartez avec le relevé et la feuille de route. Sans engagement, '
      'et sans obligation de travailler avec NAZAR ensuite.']},
 ],
 'faq': [
   ('Combien de temps dure un audit GEO ?',
    'L’audit lui-même prend neuf minutes. Le créneau réservé est de trente '
    'minutes, pour laisser la place à vos questions et à la lecture du relevé.'),
   ('Faut-il préparer quelque chose ?',
    'Non. L’adresse de votre site suffit. Le consultant interroge les moteurs '
    'en direct pendant l’échange, vous voyez les réponses en même temps que lui.'),
   ('L’audit est-il vraiment gratuit ?',
    'Oui, et sans engagement. Il n’y a ni contrepartie, ni période d’essai à '
    'résilier.'),
   ('Quelle différence avec un audit SEO ?',
    'Un audit SEO mesure des positions dans une liste de liens et l’état '
    'technique d’un site. Un audit GEO mesure ce qu’un moteur génératif '
    '<i>dit</i> de vous dans une réponse rédigée. Les deux sont liés : les pages '
    'bien positionnées dans Google ont statistiquement plus de chances d’être '
    'reprises par un modèle.'),
   ('Quels moteurs sont couverts ?',
    'ChatGPT, Perplexity, Gemini, Claude, Copilot et les AI Overviews de '
    'Google. Le choix des questions posées dépend de votre marché, pas d’une '
    'liste type.'),
   ('Au bout de combien de temps voit-on un effet ?',
    'Les premiers déplacements se mesurent en semaines : les moteurs '
    'génératifs réévaluent leurs sources plus souvent qu’un index classique ne '
    'se réorganise. Une position stable, elle, se construit sur plusieurs '
    'mois. Méfiez-vous de qui promet une citation immédiate.'),
 ],
 'voisins': voisins('agence-geo', 'consultant-geo', 'referencement-ia', 'referencement-chatgpt'),
 'cend': {
   'h2': 'Voyons ce que les IA répondent sur votre marché',
   'p': 'Neuf minutes de relevé, trente minutes de créneau, aucune préparation '
        'de votre côté. Gratuit et sans engagement.',
   'bouton': 'Réserver mon audit'},
},
]


PAGES += [

# --------------------------------------------------------------------------
{
 'slug': 'agence-geo',
 'maj': '2026-12-22',
 'cible': {'mot': 'agence geo', 'volume': 1600, 'kd': '2',
           'notes': 'agence seo ia (260), agence geo france (20)'},
 'fil': 'Agence GEO',
 'titre': 'Agence GEO : soyez cité par ChatGPT, Gemini et Perplexity',
 'desc': 'Agence GEO française : NAZAR travaille la visibilité de votre '
         'entreprise dans les réponses des IA génératives et sur Google. '
         'Audit GEO gratuit en 9 minutes.',
 'kick': 'Collectif français',
 'h1': 'Une agence GEO travaille ce que les IA disent de vous',
 'chapo': 'Le référencement classique vous place dans une liste. Le GEO vous '
          'place dans la réponse. NAZAR est un collectif de consultants qui '
          'travaille les deux, parce qu’ils se nourrissent l’un l’autre.',
 'bouton': 'Demander un audit gratuit',
 'prio': '0.9',
 'llms': 'Agence GEO : ce que fait une agence de generative engine '
         'optimization, comment en choisir une, et ce que couvre un '
         'accompagnement.',
 'service': 'Accompagnement GEO',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce qu’une agence GEO ?',
    'tete': 'Une agence GEO est une agence de référencement dont l’objectif '
            'n’est pas une position dans une liste de liens, mais une citation '
            'dans la réponse rédigée d’un moteur génératif. Elle travaille la '
            'manière dont ChatGPT, Perplexity, Gemini ou les AI Overviews de '
            'Google parlent d’une entreprise.',
    'corps': [
      'GEO est l’abréviation de <i>generative engine optimization</i>. Le '
      'marché emploie aussi AEO, pour <i>answer engine optimization</i>, et '
      'LLMO, pour <i>large language model optimization</i>. Les trois '
      'désignent le même objet : être la réponse, et pas seulement un lien '
      'parmi dix.',
      'Une agence GEO sérieuse ne remplace pas une agence SEO, elle en '
      'prolonge le travail. Les moteurs génératifs puisent largement dans ce '
      'qu’ils trouvent sur le web ouvert, et une page bien positionnée dans '
      'Google a statistiquement plus de chances d’être reprise dans une '
      'réponse générée.']},

   ENJEUX,

   {'note': 'Méthode',
    'h2': 'Que fait une agence GEO concrètement ?',
    'tete': 'Cinq chantiers, dans cet ordre, parce que chacun conditionne le '
            'suivant.',
    'pts': [
      '<b>Cartographier les questions d’achat.</b> Pas des mots-clés, des '
      'questions. Celles que vos acheteurs posent réellement à un assistant '
      'avant de vous contacter.',
      '<b>Rendre le site lisible par les modèles.</b> Structure des pages, '
      'données structurées, fichier llms.txt, accès des robots d’indexation '
      'des IA. Un modèle ne devine pas, il lit.',
      '<b>Produire le contenu qu’un modèle peut citer.</b> Une réponse '
      'complète dans les deux phrases qui suivent la question, des entités '
      'nommées explicitement, des faits vérifiables plutôt que des promesses.',
      '<b>Travailler les sources tierces.</b> Un modèle ne cite pas seulement '
      'votre site : il reprend ce qui se dit de vous ailleurs, dans les '
      'annuaires, la presse spécialisée et les comparatifs. C’est souvent le '
      'chantier le plus négligé, et le plus déterminant.',
      '<b>Mesurer, chaque semaine.</b> En relevant ce que les moteurs '
      'répondent sur un corpus de questions fixe, et en suivant trois choses : '
      'la fréquence à laquelle votre nom apparaît, les sources reprises, et '
      'les demandes entrantes qui en découlent.']},

   {'note': 'Choisir',
    'h2': 'Comment choisir son agence GEO ?',
    'tete': 'Le marché est jeune, donc peu encadré. Quatre questions suffisent '
            'à écarter l’essentiel des mauvaises surprises.',
    'pts': [
      '<b>Demandez un relevé avant de signer.</b> Une agence qui travaille '
      'vraiment le GEO peut vous montrer, en quelques minutes, ce que les '
      'moteurs répondent aujourd’hui sur votre marché. Si elle ne le fait pas, '
      'demandez pourquoi.',
      '<b>Méfiez-vous d’une promesse de position.</b> Personne ne contrôle ce '
      'qu’un modèle répond. Une agence peut travailler la probabilité d’être '
      'cité, pas la garantir. Une promesse de première place est un signal '
      'd’alarme.',
      '<b>Vérifiez qu’on vous parle des sources tierces.</b> Une offre qui ne '
      'parle que de votre site passe à côté de la moitié du sujet.',
      '<b>Demandez comment la mesure est faite.</b> Sur quel corpus de '
      'questions, à quelle fréquence, et comment vous y accédez. Sans mesure '
      'définie à l’avance, il n’y a pas de résultat opposable.']},

   {'note': 'Accompagnement',
    'h2': 'Ce que l’accompagnement NAZAR vous permet',
    'tete': 'Un accompagnement GEO ne se juge pas à une liste de livrables '
            'mais à trois capacités : savoir ce que les moteurs disent de '
            'vous, pouvoir le changer, et le vérifier. NAZAR couvre les trois, '
            'en continu.',
    'pts': [
      '<b>Savoir où vous en êtes, chaque semaine.</b> Le même corpus de '
      'questions d’achat, relevé à intervalle fixe. Vous voyez votre '
      'fréquence de citation évoluer, et celle de vos concurrents avec.',
      '<b>Corriger ce qui vous retire du jeu.</b> Accès des robots des IA, '
      'structure des pages, données structurées, temps de réponse. Des '
      'correctifs précis, que votre équipe applique ou que nous appliquons.',
      '<b>Produire les réponses que les modèles reprennent.</b> Les questions '
      'de votre marché, traitées sous la forme qu’un modèle sait extraire : '
      'la réponse en tête de section, les entités nommées, des faits datés.',
      '<b>Exister là où les modèles vont lire.</b> Annuaires professionnels, '
      'comparatifs sectoriels, publications spécialisées. C’est le chantier '
      'que la plupart des offres laissent de côté, et souvent celui qui '
      'décide.',
      '<b>Arbitrer sur des chiffres plutôt que sur des impressions.</b> '
      'Chaque décision s’appuie sur un relevé daté, opposable, pas sur '
      'l’intuition d’un consultant.'],
    'fin': [
      'Le périmètre se décide après l’audit, jamais avant. Un marché où trois '
      'acteurs sont déjà cités partout ne demande pas le même travail qu’un '
      'marché où les modèles hésitent encore, et personne ne peut en juger '
      'sans avoir regardé. C’est précisément ce que l’audit gratuit sert à '
      'établir.']},
 ],
 'faq': [
   ('Quelle différence entre une agence SEO et une agence GEO ?',
    'Une agence SEO vise une position dans la liste de résultats de Google. '
    'Une agence GEO vise une citation dans une réponse rédigée par un modèle. '
    'Les méthodes se recoupent en partie, mais l’objet mesuré n’est pas le '
    'même, et le GEO ajoute un chantier que le SEO ignore : ce qui se dit de '
    'vous sur les sources tierces.'),
   ('Faut-il arrêter le référencement classique ?',
    'Non, et ce serait contre-productif. Les moteurs génératifs s’appuient en '
    'grande partie sur le web ouvert. Un bon socle SEO augmente mécaniquement '
    'vos chances d’être repris dans une réponse générée.'),
   ('Le GEO a-t-il un intérêt en B2B ?',
    'C’est même là qu’il est le plus rentable. En B2B, l’achat commence par '
    'une phase de recherche longue, et cette phase se déplace vers les '
    'assistants. Un dirigeant qui cherche un prestataire pose aujourd’hui sa '
    'question à une IA avant d’ouvrir un moteur de recherche.'),
   ('NAZAR travaille-t-elle avec des entreprises hors de Paris ?',
    'Oui. NAZAR est un collectif, le travail se fait à distance et '
    'l’accompagnement couvre la France entière. Le siège est à Paris, mais '
    'rien dans la mission ne dépend d’une implantation géographique.'),
   ('Combien de temps avant de voir un résultat ?',
    'Les premiers déplacements se mesurent en semaines, une position stable '
    'en mois. Les moteurs génératifs réévaluent leurs sources souvent, ce qui '
    'joue dans les deux sens : on gagne une citation plus vite qu’une '
    'position Google, et on la perd aussi plus vite si le travail s’arrête.'),
 ],
 'voisins': voisins('audit-geo', 'consultant-geo', 'referencement-ia', 'referencement-chatgpt'),
 'cend': {
   'h2': 'Commençons par regarder ce qui se dit de vous',
   'p': 'L’audit GEO est gratuit et sans engagement. Neuf minutes de relevé, '
        'en direct, avec un consultant.',
   'bouton': 'Demander un audit gratuit'},
},

# --------------------------------------------------------------------------
{
 'slug': 'agence-seo',
 'cible': {'mot': 'agence seo', 'volume': 25250, 'kd': 22,
           'notes': 'consultant seo, agence de referencement, expert seo, '
                    'freelance seo, specialiste seo, seo entreprise'},
 'fil': 'Agence SEO',
 'titre': 'Agence SEO : être trouvé sur Google et cité par les IA',
 'desc': 'Ce que fait une agence SEO, les trois types de référencement, ce qui '
         'fait varier un tarif, et comment choisir. Audit gratuit en 9 minutes.',
 'kick': 'Deux terrains, pas un',
 'h1': 'Une agence SEO vous rend trouvable. Nous ajoutons d’être cité.',
 'chapo': 'Une agence SEO travaille la position de votre site dans les '
          'résultats de Google, sans publicité. NAZAR fait ce travail, et y '
          'ajoute celui que peu d’agences mesurent encore : la place de votre '
          'entreprise dans les réponses de ChatGPT, de Gemini et des aperçus '
          'IA de Google. Les deux se nourrissent l’un de l’autre, et aucun ne '
          'remplace l’autre.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.9',
 'llms': 'Agence SEO : definition, les trois types de referencement, ce qui '
         'fait varier un tarif, comment choisir, et l articulation entre SEO '
         'et citation par les IA.',
 'service': 'Référencement naturel et référencement IA',
 'maj': '2026-12-21',
 'blocs': [
  {'note': 'L’essentiel',
   'h2': 'Agence SEO : l’essentiel en une minute',
   'tete': 'Une agence SEO améliore la position de vos pages dans les '
           'résultats de Google, par le contenu, la technique et la réputation '
           'du site. Elle ne paie pas pour cette place, contrairement à une '
           'agence de publicité : elle la gagne.',
   'pts': ['<b>Ce n’est pas de la publicité.</b> Le référencement naturel ne '
           's’achète pas au clic. Il se construit, il met des mois, et il ne '
           's’arrête pas le jour où le budget s’arrête.',
           '<b>Ce n’est pas instantané.</b> Les premiers mouvements se voient '
           'en quelques semaines sur des requêtes peu disputées, en plusieurs '
           'mois sur les autres. Une agence qui promet la première place sous '
           'trente jours promet ce qu’elle ne contrôle pas.',
           '<b>Ce n’est plus seulement Google.</b> Une part croissante des '
           'questions trouve sa réponse dans un texte généré, sans liste de '
           'liens. Être bien classé ne garantit plus d’être lu.']},

  {'note': 'Définition',
   'h2': 'C’est quoi une agence SEO ?',
   'tete': 'C’est une entreprise qui travaille la visibilité d’un site dans '
           'les résultats non payants des moteurs de recherche. Elle agit sur '
           'trois leviers : ce que le site dit, la façon dont il est construit, '
           'et ce que les autres sites disent de lui.',
   'corps': ['La confusion la plus fréquente est avec une agence de publicité '
             'en ligne, qui achète des emplacements. Les deux métiers se '
             'complètent mais ne se remplacent pas : l’un loue une visibilité '
             'tant qu’il paie, l’autre construit un actif qui reste.',
             'Une agence sérieuse commence par mesurer avant de produire. Si '
             'la première proposition qu’on vous fait est un nombre d’articles '
             'par mois, sans avoir regardé sur quelles requêtes vous sortez '
             'déjà, l’ordre est inversé.']},

  {'note': 'Vocabulaire',
   'h2': 'Qu’est-ce que veut dire SEO ?',
   'tete': 'SEO est l’abréviation de <i>search engine optimization</i>, '
           'l’optimisation pour les moteurs de recherche. En français, on dit '
           'référencement naturel, ou référencement organique.',
   'corps': ['Le mot « naturel » marque l’opposition au référencement payant, '
             'le SEA, qui désigne les annonces. Un troisième sigle a rejoint '
             'le vocabulaire depuis peu : le GEO, pour <i>generative engine '
             'optimization</i>, qui vise les réponses des IA. Nous expliquons '
             'en détail <a href="/blog/geo-vs-seo">ce qui sépare ces deux '
             'disciplines</a>, et pourquoi elles se travaillent ensemble.']},

  {'note': 'Les trois terrains',
   'h2': 'Quels sont les 3 types de SEO ?',
   'tete': 'Le SEO technique, le SEO éditorial et le SEO hors site. Un site '
           'peut être excellent sur deux et invisible à cause du troisième : '
           'ils ne s’additionnent pas, ils se conditionnent.',
   'tableau': {'entetes': ['Type', 'Ce qu’il traite', 'Symptôme quand il manque'],
               'lignes': [
                 ['Technique',
                  'Indexation, vitesse, structure, accès des robots',
                  'Des pages excellentes que Google n’a jamais explorées'],
                 ['Éditorial',
                  'Ce que disent les pages, et pour quelle question',
                  'Du trafic sur des requêtes qui n’achètent rien'],
                 ['Hors site',
                  'Les liens et les mentions sur d’autres sites',
                  'Un site irréprochable que personne ne cite']]},
   'fin': ['Cet ordre est aussi celui des priorités. Produire du contenu sur un '
           'site que les robots lisent mal revient à imprimer des affiches pour '
           'les coller dans une cave. Google documente ces fondamentaux dans '
           'son <a href="https://developers.google.com/search/docs/fundamentals/seo-starter-guide" '
           'rel="nofollow">guide de démarrage officiel</a>, qui reste la '
           'meilleure référence gratuite sur le sujet.',
           'La part technique dépend beaucoup de l’outil qui fabrique les '
           'pages. Sur le plus répandu d’entre eux, nous listons les points de '
           'contrôle dans notre page sur le <a href="/agence-seo-wordpress">'
           'référencement d’un site WordPress</a>. Pour une entreprise de proximité, '
           'c’est le <a href="/agence-seo-local">bloc local</a> qui décide, et il '
           'ne compte que trois places.']},

  {'note': 'Budget',
   'h2': 'Quels sont les tarifs d’une agence SEO ?',
   'tete': 'Il n’existe pas de prix de marché, parce qu’on n’achète pas un '
           'livrable mais du temps d’expert. Trois modes de facturation '
           'coexistent, et c’est le mode choisi, plus que le montant, qui '
           'détermine ce que vous obtiendrez.',
   'tableau': {'entetes': ['Mode', 'Ce qu’il convient de faire', 'Le risque'],
               'lignes': [
                 ['Forfait mensuel',
                  'Un accompagnement long, avec un volume de travail régulier',
                  'Payer un abonnement sans savoir ce qui est fait'],
                 ['Au projet',
                  'Un audit, une refonte, une migration',
                  'Repartir sans personne pour appliquer les recommandations'],
                 ['À la journée',
                  'Un besoin ponctuel, ou renforcer une équipe interne',
                  'Un suivi qui s’arrête avec la journée payée']]},
   'fin': ['Ce qui fait réellement varier un devis : le nombre de pages à '
           'traiter, le niveau de concurrence sur vos requêtes, l’état '
           'technique du site au départ, et le fait que la production de '
           'contenu soit incluse ou non. Demandez toujours que ces quatre '
           'points figurent noir sur blanc.',
           'Chez NAZAR, le chiffrage vient après l’audit gratuit, pas avant : '
           'tant que nous n’avons pas vu ce que les moteurs répondent sur '
           'votre marché, tout montant annoncé serait arbitraire. [tarifs '
           'NAZAR à publier]']},

  {'note': 'Méthode', 'sombre': True,
   'h2': 'Comment ça fonctionne, étape par étape',
   'tete': 'Quatre temps, et le premier décide de la valeur des trois autres. '
           'Tant que l’on n’a pas relevé où vous sortez déjà et qui sort à '
           'votre place, tout le reste est une supposition coûteuse.',
   'etapes': [
     {'t': 'Mesurer l’existant', 'part': '100%', 'cle': True,
      'ici': 'Avant toute production',
      'd': 'Les requêtes sur lesquelles le site apparaît déjà, celles où il est '
           'absent, et qui occupe les places. Sur Google comme dans les '
           'réponses générées par les IA.'},
     {'t': 'Corriger la base technique', 'part': '70%',
      'd': 'Indexation, vitesse, structure, accès des robots. Ce sont les '
           'corrections les moins visibles et les plus rentables, parce '
           'qu’elles débloquent tout le reste.'},
     {'t': 'Écrire pour une question précise', 'part': '45%',
      'd': 'Une page, une intention de recherche. Deux pages qui visent la '
           'même question se font concurrence entre elles et se neutralisent.'},
     {'t': 'Exister ailleurs que sur son site', 'part': '25%',
      'd': 'Liens, citations, mentions dans des sources que les moteurs et les '
           'modèles consultent. C’est le levier le plus lent et le plus '
           'durable.'}]},

  {'note': 'Ce qui change', 'sombre': True,
   'h2': 'Ce que ça change pour une entreprise',
   'tete': 'Le SEO classique vous rend trouvable. Il ne vous rend plus '
           'systématiquement visible. C’est la rupture des deux dernières '
           'années, et elle est mesurable.',
   'pts': ['<b>Une réponse générée ne retient que quelques sources.</b> Le 21 '
           'décembre 2026, sur la requête « agence seo », l’aperçu IA de Google '
           'citait neuf sources. Neuf places, là où une page de résultats en '
           'affiche dix plus les suivantes.',
           '<b>Être premier ne suffit plus à être lu.</b> Quand la réponse '
           'figure en haut de la page, une partie des visiteurs n’a plus de '
           'raison de cliquer. Le classement reste utile, il n’est plus la '
           'finalité.',
           '<b>Les deux travaux se nourrissent l’un de l’autre.</b> Une page '
           'bien construite pour Google est plus facile à extraire pour un '
           'modèle. C’est pourquoi nous ne vendons pas le '
           '<a href="/referencement-ia">référencement IA</a> comme une '
           'prestation séparée du SEO.']},

  {'note': 'Choisir',
   'h2': 'Comment choisir son agence SEO ?',
   'tete': 'À quatre questions, et les réponses s’obtiennent en un rendez-vous. '
           'Elles trient plus efficacement qu’un comparatif, parce qu’elles '
           'portent sur la méthode et non sur la promesse.',
   'pts': ['<b>Que mesurez-vous avant de commencer ?</b> Une agence qui '
           'commence par produire sans relever l’existant vend du volume, pas '
           'un résultat.',
           '<b>Qui écrit, et avec quelle connaissance de mon métier ?</b> Le '
           'contenu générique ne se distingue plus de celui des concurrents, '
           'ni pour un lecteur ni pour un modèle.',
           '<b>Que se passe-t-il si j’arrête au bout de six mois ?</b> Un '
           'travail bien fait laisse un actif. Une réponse embarrassée indique '
           'une dépendance organisée.',
           '<b>Que répondent les IA sur mon marché aujourd’hui ?</b> Si la '
           'question surprend votre interlocuteur, vous saurez sur quel terrain '
           'il ne vous accompagnera pas.'],
   'fin': ['La dernière question est celle que nous traitons en premier. '
           'L’<a href="/audit-geo">audit GEO</a> y répond en neuf minutes, '
           'devant vous, sur vos propres requêtes, et vous repartez avec le '
           'relevé que vous travailliez ensuite avec nous ou non.']}],
 'faq': [
  ('Quelles sont les 10 meilleures agences SEO ?',
   'Aucun classement objectif n’existe, et ceux qui circulent sont presque tous '
   'rédigés par des agences qui s’y placent, ou vendus à celles qui y figurent. '
   'Un critère vérifiable vaut mieux qu’un rang : demandez à chaque agence ce '
   'qu’elle mesure avant de commencer, et comparez les réponses.'),
  ('Combien de temps avant de voir des résultats ?',
   'Quelques semaines sur des requêtes peu disputées, plusieurs mois sur les '
   'termes concurrentiels. Les corrections techniques agissent le plus vite, '
   'les liens et les mentions le plus lentement. Toute promesse de première '
   'place sous trente jours porte sur ce qu’aucune agence ne contrôle.'),
  ('Quelle différence entre une agence SEO et un consultant SEO ?',
   'Le périmètre et la disponibilité, pas la compétence. Un consultant '
   'intervient seul, souvent en appui d’une équipe interne. Une agence réunit '
   'plusieurs métiers, technique, rédaction, netlinking. Nous détaillons le '
   'métier sur notre page consacrée au consultant GEO.'),
  ('Le SEO est-il mort à cause de l’IA ?',
   'Non, mais il ne suffit plus. Les moteurs génératifs s’appuient sur les '
   'mêmes index et les mêmes signaux de qualité : un site mal indexé n’est ni '
   'bien classé ni cité. Le SEO reste la condition d’entrée, la citation est '
   'devenue l’objectif.'),
  ('Faut-il choisir entre SEO et publicité Google ?',
   'Non, les deux répondent à des besoins différents. La publicité donne de la '
   'visibilité immédiate et s’arrête avec le budget. Le référencement naturel '
   'met des mois et continue de produire ensuite. Les entreprises qui '
   'réussissent utilisent le premier pour tester, le second pour durer.')],
 'voisins': voisins('audit-geo', 'agence-geo', 'referencement-ia', 'consultant-geo'),
 'cend': {
   'h2': 'Et sur votre marché, que répondent Google et les IA ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'paris',
 'parent': 'agence-seo',
 'zone': 'Paris',
 'cible': {'mot': 'agence seo paris', 'volume': 6120, 'kd': 20,
           'notes': 'consultant seo paris, agence de referencement paris, '
                    'freelance seo paris, expert seo paris'},
 'fil': 'Paris',
 'titre': 'Agence SEO Paris : être trouvé et cité par les IA',
 'desc': 'Agence SEO et GEO à Paris. Le relevé du marché parisien au 22 '
         'décembre 2026, ce que nous faisons, et comment nous joindre. Audit '
         'gratuit en 9 minutes.',
 'kick': '10 rue de Penthièvre, 75008',
 'h1': 'Votre agence SEO et GEO à Paris',
 'chapo': 'NAZAR est installée dans le 8e arrondissement et travaille deux '
          'terrains à la fois : votre position dans les résultats de Google, '
          'et votre présence dans les réponses de ChatGPT, de Gemini et des '
          'aperçus IA. Sur « agence seo paris », nous avons relevé le marché '
          'ce matin. Ce qu’il montre est en bas de cette page, chiffres à '
          'l’appui.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Agence SEO et GEO a Paris, 8e arrondissement. Releve du marche '
         'parisien, methode, et prise de contact.',
 'service': 'Référencement naturel et référencement IA à Paris',
 'maj': '2026-12-22',
 'blocs': [
  {'note': 'Relevé du 22 décembre 2026',
   'h2': 'Pourquoi Paris est le marché SEO le plus disputé de France',
   'tete': 'Parce que la première page de Google n’y appartient plus aux '
           'agences. Sur « agence seo paris », relevé ce matin depuis Paris, '
           'la moitié du top 10 est occupée par des annuaires et des '
           'comparatifs, pas par des prestataires.',
   'tableau': {'entetes': ['Ce que Google affiche', 'Sur « agence seo paris »'],
               'lignes': [
                 ['Résultats organiques', '5 agences et 5 annuaires ou comparatifs'],
                 ['Pack local', '3 établissements, notés 4,9 et 5,0'],
                 ['Avis sur ces trois fiches', 'de 29 à 84'],
                 ['Aperçu IA', 'présent, 10 sources citées']]},
   'fin': ['Pour une entreprise parisienne qui cherche un prestataire, la '
           'conséquence est directe : elle tombe d’abord sur des classements '
           'qu’elle n’a pas demandés, souvent rédigés par des agences qui s’y '
           'placent elles-mêmes. Le choix se fait donc rarement sur la '
           'première page, et presque toujours sur la recommandation ou sur '
           'ce qu’une IA répond.',
           'La barre d’entrée est au moins lisible : trois fiches occupent le '
           'pack local, notées 4,9 à 5,0, avec 29 à 84 avis.']},

  {'note': 'La question posée',
   'h2': 'Quelle est la meilleure agence SEO à Paris ?',
   'tete': 'Il n’en existe pas au sens absolu, et aucun des classements qui '
           'circulent sur cette requête ne repose sur une mesure. Ce qui se '
           'vérifie, en revanche, c’est quelles agences les moteurs citent '
           'réellement quand on leur pose la question.',
   'corps': ['Nous ne figurons pas dans cet aperçu IA. Nous l’écrivons parce '
             'que c’est vérifiable en trente secondes, et parce qu’une agence '
             'qui prétend l’inverse sur sa propre page ne vous apprend rien.',
             'Le critère qui trie vraiment tient en une question à poser à '
             'chaque prestataire : que mesurez-vous avant de commencer ? Une '
             'agence qui propose un nombre d’articles par mois sans avoir '
             'regardé où vous sortez déjà vend du volume. Les autres critères '
             'de choix sont détaillés sur notre page '
             '<a href="/agence-seo">agence SEO</a>.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’une agence SEO ?',
   'tete': 'Il n’y a pas de prix de marché, à Paris pas plus qu’ailleurs : on '
           'n’achète pas un livrable mais du temps d’expert. Ce qui change à '
           'Paris, c’est le niveau de concurrence sur les requêtes, qui '
           'allonge le travail et donc la facture.',
   'corps': ['Quatre éléments font varier un devis : le nombre de pages, la '
             'concurrence sur vos requêtes, l’état technique du site au '
             'départ, et le contenu inclus ou non. Le détail des trois modes '
             'de facturation est sur notre '
             '<a href="/agence-seo">page dédiée au métier</a>.',
             'Chez NAZAR, le chiffrage vient après l’audit gratuit : tant que '
             'nous n’avons pas vu ce que les moteurs répondent sur votre '
             'marché, tout montant annoncé serait arbitraire.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Paris',
   'tete': 'Le même travail que partout, avec une différence qui compte ici : '
           'sur un marché où la première page est saturée d’annuaires, gagner '
           'des places coûte plus cher que de devenir la source que les IA '
           'citent. Nous commençons donc par le second.',
   'pts': ['<b>Relever avant de produire.</b> Les questions que posent vos '
           'acheteurs, qui est nommé dans les réponses, et où vous êtes '
           'absent. Sur Google et dans les moteurs génératifs.',
           '<b>Réparer la base technique.</b> Indexation, vitesse, structure, '
           'accès des robots. Les corrections les moins visibles et les plus '
           'rentables, parce qu’elles conditionnent tout le reste.',
           '<b>Écrire pour une question entière.</b> Une page, une intention. '
           'Deux pages qui visent la même question se neutralisent, et c’est '
           'l’erreur la plus fréquente sur les sites que nous reprenons.',
           '<b>Exister ailleurs que sur votre site.</b> Comparatifs, '
           'sélections sectorielles, vidéos. Sur « agence seo paris », '
           'YouTube figure parmi les dix sources de l’aperçu IA : la vidéo '
           'est un emplacement, pas un canal annexe.']},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Les deux reposent sur le même index et les mêmes signaux de '
           'qualité : un site mal indexé n’est ni bien classé ni cité. Mais '
           'le nombre de places change tout. Dix liens d’un côté, dix sources '
           'de l’autre sur cette requête, et aucune page deux.',
   'corps': ['Une entreprise parisienne bien classée peut être totalement '
             'absente des réponses générées sans le savoir, puisque aucun '
             'outil ne l’en avertit. C’est le cas que nous rencontrons le '
             'plus souvent en audit, et c’est pourquoi nous ne vendons pas le '
             '<a href="/referencement-ia">référencement IA</a> séparément du '
             'SEO : les deux se travaillent avec les mêmes pages.']},

  CONTACT_VILLE],
 'faq': [
  ('Travaillez-vous uniquement avec des entreprises parisiennes ?',
   'Non. Nos bureaux sont dans le 8e arrondissement et une partie de nos '
   'clients est en Île-de-France, mais le travail se fait à distance aussi '
   'bien qu’en présentiel. Le collectif intervient partout en France.'),
  ('Faut-il une fiche Google Business Profile pour sortir à Paris ?',
   'Pour figurer dans le pack local, oui : c’est le bloc de trois '
   'établissements avec une carte, et il n’affiche que des fiches. Sur « '
   'agence seo paris », les trois fiches présentes sont notées 4,9 et 5,0 '
   'avec 29 à 84 avis. Pour les résultats classiques et les réponses IA, la '
   'fiche n’est pas nécessaire.'),
  ('Combien de temps avant de voir des résultats à Paris ?',
   'Plus longtemps qu’ailleurs sur les requêtes locales disputées, parce que '
   'la première page y est occupée par des annuaires installés depuis des '
   'années. En revanche la présence dans les réponses générées peut '
   's’obtenir plus vite, car elle ne dépend pas du même classement.'),
  ('Faites-vous du SEO et du GEO séparément ?',
   'Non, et c’est volontaire. Les deux reposent sur les mêmes pages et les '
   'mêmes signaux. Les vendre séparément reviendrait à facturer deux fois un '
   'travail qui se fait en une seule passe.')],
 'voisins': voisins('audit-geo', 'agence-seo', 'agence-seo-bordeaux', 'referencement-ia'),
 'cend': {
   'h2': 'Que répondent Google et les IA sur votre marché parisien ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'bordeaux',
 'parent': 'agence-seo',
 'zone': 'Bordeaux',
 'cible': {'mot': 'agence seo bordeaux', 'volume': 2860, 'kd': 1,
           'notes': 'consultant seo bordeaux, referencement naturel bordeaux, '
                    'expert seo bordeaux, audit seo bordeaux'},
 'fil': 'Bordeaux',
 'titre': 'Agence SEO Bordeaux : un marché encore ouvert',
 'desc': 'Agence SEO et GEO à Bordeaux. Relevé du 22 décembre 2026 : deux '
         'avis suffisent pour entrer dans le pack local. Audit gratuit en '
         '9 minutes.',
 'kick': 'Relevé du 22 décembre 2026',
 'h1': 'Agence SEO et GEO à Bordeaux : la place est encore prenable',
 'chapo': 'Le marché bordelais du référencement est nettement moins encombré '
          'que celui de Paris, et c’est mesurable plutôt que supposé. Nous '
          'avons relevé les deux ce matin, à quelques heures d’intervalle. '
          'L’écart est assez net pour changer ce qu’une entreprise bordelaise '
          'a intérêt à faire en premier.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Agence SEO et GEO a Bordeaux. Releve compare du marche bordelais et '
         'du marche parisien, et ce qu il implique pour une entreprise locale.',
 'service': 'Référencement naturel et référencement IA à Bordeaux',
 'maj': '2026-12-22',
 'blocs': [
  {'note': 'Relevé du 22 décembre 2026',
   'h2': 'Bordeaux est un marché ouvert, et c’est mesurable',
   'tete': 'Deux avis suffisent aujourd’hui pour figurer dans le pack local de '
           'Google sur « agence seo bordeaux ». À Paris, les trois fiches '
           'affichées en comptent de 29 à 84. C’est le même bloc, le même '
           'jour, et le même moteur.',
   'tableau': {'entetes': ['Relevé ce matin', 'Bordeaux', 'Paris'],
               'lignes': [
                 ['Avis des fiches du pack local', '<b>1 et 2</b>', '29 à 84'],
                 ['Annuaires dans le top 10', '3', '5'],
                 ['Agences dans le top 10', '<b>7</b>', '5'],
                 ['Sources citées par l’aperçu IA', '8', '10'],
                 ['Difficulté estimée de la requête', '<b>1 sur 100</b>', '20 sur 100']]},
   'fin': ['Trois choses se lisent dans ce tableau. La première page bordelaise '
           'appartient encore aux agences, pas aux annuaires, contrairement à '
           'Paris où la moitié des places est occupée par des classements. '
           'L’aperçu IA y retient huit sources au lieu de dix, donc moins de '
           'concurrence pour un emplacement déjà rare. Et surtout, la barre du '
           'pack local est basse au point d’être atteignable en quelques '
           'semaines.',
           'Ce n’est pas une situation durable. Les marchés régionaux se '
           'referment à mesure que les annuaires nationaux les indexent, et '
           'c’est exactement ce qui s’est produit à Paris.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’une agence SEO ?',
   'tete': 'Il n’existe pas de prix de marché, puisqu’on achète du temps '
           'd’expert et non un livrable. Mais à volume de travail égal, une '
           'requête bordelaise coûte moins cher à travailler qu’une requête '
           'parisienne, simplement parce qu’il y a moins de monde à dépasser.',
   'corps': ['C’est l’intérêt pratique du relevé ci-dessus : sur un marché '
             'estimé à 1 sur 100 en difficulté, l’effort porte plus vite, donc '
             'l’enveloppe nécessaire est plus faible. Les trois modes de '
             'facturation et les quatre éléments qui font varier un devis sont '
             'détaillés sur notre <a href="/agence-seo">page dédiée au '
             'métier</a>.',
             'Chez NAZAR, le chiffrage vient après l’audit gratuit, jamais '
             'avant.']},

  {'note': 'Formation',
   'h2': 'Où puis-je trouver une formation SEO à Bordeaux ?',
   'tete': 'Google pose cette question dans son bloc « Autres questions » sur '
           'cette requête, ce qu’il ne fait pas à Paris. Les écoles et '
           'organismes bordelais en proposent, et nous formons nous-mêmes des '
           'équipes, à distance ou sur place.',
   'corps': ['Notre <a href="/formation-geo">formation</a> porte sur le '
             'référencement dans les IA génératives plutôt que sur le SEO '
             'classique, parce que c’est là que les équipes internes manquent '
             'de repères. Si votre besoin est le SEO technique de base, un '
             'organisme certifié Qualiopi sera mieux placé que nous, et nous '
             'vous le dirons.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Bordeaux',
   'tete': 'Sur un marché aussi ouvert, l’ordre des travaux change. À Paris '
           'nous commençons par la citation dans les IA, parce que gagner des '
           'places organiques y coûte trop cher. À Bordeaux, les deux sont '
           'atteignables en même temps.',
   'pts': ['<b>Ouvrir une fiche d’établissement et la faire noter.</b> Avec une '
           'et deux évaluations, les fiches du pack local bordelais affichent '
           'la barre la plus basse des quatre villes que nous avons relevées. '
           'C’est le geste au meilleur rapport effort sur résultat, et il ne '
           'demande aucune agence.'] + METHODE_VILLE},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Les deux reposent sur le même index et les mêmes signaux : un site '
           'mal indexé n’est ni bien classé ni cité. Sur « agence seo '
           'bordeaux », l’aperçu IA retient huit sources. Huit places, sans '
           'page deux.',
   'corps': ['Une entreprise bordelaise bien classée peut être absente de ces '
             'huit sources sans jamais le savoir, puisque aucun outil ne l’en '
             'avertit. C’est pourquoi nous ne vendons pas le '
             '<a href="/referencement-ia">référencement IA</a> séparément du '
             'SEO : les deux se travaillent avec les mêmes pages.']},

  CONTACT_VILLE],
 'faq': [
  ('Quelle est la meilleure agence SEO ?',
   'Aucun classement objectif n’existe, et ceux qui circulent sur Bordeaux '
   'sont pour la plupart des comparatifs rédigés par des éditeurs qui vendent '
   'du référencement. Le critère qui trie vraiment : demandez à chaque '
   'prestataire ce qu’il mesure avant de commencer.'),
  ('Faut-il une agence locale pour se référencer à Bordeaux ?',
   'Non pour le travail lui-même, qui se fait à distance sans perte. Oui pour '
   'une chose précise : la fiche d’établissement et les avis, qui demandent '
   'une adresse réelle dans la ville. Une agence qui vous promet le pack local '
   'sans que vous ayez d’implantation bordelaise vous vend ce qu’elle ne peut '
   'pas livrer.'),
  ('Combien de temps avant de voir des résultats à Bordeaux ?',
   'Plus vite qu’à Paris, et le relevé de cette page explique pourquoi : moins '
   'd’annuaires installés, une barre d’avis basse, une difficulté estimée à 1 '
   'sur 100 contre 20 pour la requête parisienne. Les corrections techniques '
   'agissent en quelques semaines, les mentions chez des tiers en quelques '
   'mois.'),
  ('Travaillez-vous ailleurs qu’à Bordeaux ?',
   'Oui, partout en France. Nous avons publié le même type de relevé pour '
   '<a href="/agence-seo/paris">Paris</a>, et les deux marchés n’ont presque '
   'rien en commun.')],
 'voisins': voisins('audit-geo', 'agence-seo', 'agence-seo-paris', 'agence-seo-lyon'),
 'cend': {
   'h2': 'Et sur votre marché bordelais, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'lyon',
 'parent': 'agence-seo',
 'zone': 'Lyon',
 'cible': {'mot': 'consultant seo lyon', 'volume': 3350, 'kd': 16,
           'notes': 'agence seo lyon, referencement naturel lyon, expert seo '
                    'lyon, freelance seo lyon, audit seo lyon'},
 'fil': 'Lyon',
 'titre': 'Consultant SEO Lyon : un marché de personnes',
 'desc': 'Consultant SEO et GEO à Lyon. Relevé du 23 décembre 2026 : à Lyon, '
         'les premiers résultats sont des personnes, pas des agences. Audit '
         'gratuit en 9 minutes.',
 'kick': 'Relevé du 23 décembre 2026',
 'h1': 'Consultant SEO et GEO à Lyon',
 'chapo': 'À Lyon, les entreprises ne cherchent pas une agence : elles '
          'cherchent quelqu’un. C’est ce que montre la première page de '
          'Google sur « consultant seo lyon », relevée ce matin, et c’est le '
          'contraire de ce que nous avons relevé à Paris et à Bordeaux. '
          'NAZAR est un collectif de consultants, ce qui tombe bien, mais '
          'cela change ce qu’une entreprise lyonnaise doit regarder avant de '
          'choisir.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Consultant SEO et GEO a Lyon. Releve compare des marches lyonnais, '
         'bordelais et parisien, et ce qu il implique pour une entreprise '
         'locale.',
 'service': 'Référencement naturel et référencement IA à Lyon',
 'maj': '2026-12-23',
 'blocs': [
  {'note': 'Relevé du 23 décembre 2026',
   'h2': 'À Lyon, le marché est fait de personnes, pas d’agences',
   'tete': 'Les deux premiers résultats organiques sur « consultant seo lyon » '
           'sont des sites personnels, au nom d’une personne. Trois places de '
           'marché de freelances occupent le reste du top 10. Aucune des deux '
           'autres villes que nous avons relevées cette semaine ne ressemble à '
           'ça.',
   'tableau': {'entetes': ['Relevé cette semaine', 'Lyon', 'Bordeaux', 'Paris'],
               'lignes': [
                 ['Premiers résultats',
                  '<b>2 personnes</b>', 'des agences', 'des agences'],
                 ['Places de marché de freelances dans le top 10',
                  '<b>3</b>', '0', '0'],
                 ['Avis des fiches du pack local', '4 et 41', '1 et 2', '29 à 84'],
                 ['Sources citées par l’aperçu IA', '8', '8', '10'],
                 ['Difficulté estimée', '16 sur 100', '1 sur 100', '20 sur 100']]},
   'fin': ['La conséquence est concrète pour une entreprise lyonnaise : la '
           'comparaison ne se fait pas entre des structures mais entre des '
           'personnes, avec ce que cela implique de dépendance à une seule. '
           'C’est confortable tant que la personne est disponible, et '
           'problématique le jour où elle ne l’est plus.',
           'C’est aussi pour cette raison que le pack local lyonnais est '
           'disparate : une fiche à 41 avis y voisine avec une fiche à 4. La '
           'barre d’entrée n’est pas celle de Paris, où il en faut trente.']},

  {'note': 'Définition',
   'h2': 'C’est quoi un consultant SEO ?',
   'tete': 'C’est une personne qui travaille la visibilité d’un site dans les '
           'résultats de recherche, seule plutôt qu’au sein d’une structure. '
           'Elle intervient souvent en appui d’une équipe interne, sur un '
           'périmètre défini et pour une durée délimitée.',
   'corps': ['La différence avec une agence n’est pas la compétence mais le '
             'périmètre et la continuité. Un consultant couvre ce qu’il sait '
             'faire ; une agence réunit plusieurs métiers, technique, '
             'rédaction, netlinking, et absorbe une absence. Nous détaillons '
             'le métier et ses livrables sur notre page '
             '<a href="/consultant-geo">consultant GEO</a>.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’un consultant SEO ?',
   'tete': 'Il se facture presque toujours à la journée, là où une agence '
           'propose plutôt un forfait mensuel. C’est la différence la plus '
           'structurante entre les deux : on achète des jours identifiables '
           'plutôt qu’un accompagnement continu.',
   'corps': ['Ce qui fait varier un tarif journalier : l’ancienneté, la '
             'spécialisation, et le fait que la production de contenu soit '
             'incluse ou non. Demandez systématiquement combien de jours sont '
             'prévus, et ce qui se passe au-delà. Les trois modes de '
             'facturation sont comparés sur notre '
             '<a href="/agence-seo">page dédiée au métier</a>.',
             'Chez NAZAR, le chiffrage vient après l’audit gratuit, jamais '
             'avant.']},

  {'note': 'Choisir',
   'h2': 'Qui sont les meilleurs consultants SEO ?',
   'tete': 'Aucun classement objectif n’existe, et sur Lyon la question est '
           'd’autant plus piégeuse que trois des dix premiers résultats sont '
           'des places de marché qui vivent de la mise en relation. Leur '
           'classement reflète leur modèle économique, pas une mesure.',
   'corps': ['Deux questions trient mieux qu’un palmarès. Que mesurez-vous '
             'avant de commencer ? Et que se passe-t-il si vous n’êtes pas '
             'disponible pendant trois semaines ? La seconde n’a de sens que '
             'face à un indépendant, et c’est précisément à Lyon qu’elle se '
             'pose le plus souvent.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Lyon',
   'tete': 'NAZAR est un collectif de consultants, pas une agence au sens '
           'classique ni un indépendant isolé. Sur un marché lyonnais fait de '
           'personnes, cela répond à la question de la continuité sans perdre '
           'l’interlocuteur unique.',
   'pts': ['<b>Devenir une entité que le modèle sait nommer.</b> Sur un marché '
           'où les deux premiers résultats sont des personnes, une société qui '
           'n’apparaît que sous le nom de son dirigeant se rend difficile à '
           'citer. C’est le premier point que nous corrigeons à '
           'Lyon.'] + METHODE_VILLE},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Les deux reposent sur le même index et les mêmes signaux de '
           'qualité : un site mal indexé n’est ni bien classé ni cité. Ce qui '
           'change est le nombre de places, et le fait qu’une réponse générée '
           'nomme souvent une personne plutôt qu’une entreprise.',
   'corps': ['Sur un marché de consultants, cette nuance compte : être cité '
             'suppose d’être une entité que le modèle sait nommer. Une '
             'entreprise lyonnaise qui n’apparaît que sous le nom de son '
             'dirigeant se rend difficile à citer. C’est une des choses que '
             'nous corrigeons en premier, et le mécanisme est expliqué sur '
             'notre page <a href="/referencement-ia">référencement IA</a>.']},

  CONTACT_VILLE],
 'faq': [
  ('Quel est le salaire moyen d’un consultant SEO ?',
   'Google pose cette question sur cette requête, mais elle vient de '
   'personnes qui veulent devenir consultant, pas en recruter un. Nous ne '
   'publions pas de fourchette que nous n’avons pas mesurée nous-mêmes. Si '
   'vous cherchez à recruter, le sujet utile est le tarif journalier, traité '
   'plus haut.'),
  ('Vaut-il mieux un consultant indépendant ou un collectif ?',
   'Cela dépend de ce que vous craignez le plus. Un indépendant coûte moins '
   'cher et connaît votre dossier par cœur ; il s’arrête quand il s’arrête. '
   'Un collectif absorbe une absence et couvre plusieurs métiers, au prix '
   'd’une relation un peu moins directe.'),
  ('Faut-il un consultant lyonnais pour se référencer à Lyon ?',
   'Non pour le travail, qui se fait à distance sans perte. Oui pour la fiche '
   'd’établissement et les avis, qui demandent une adresse réelle dans la '
   'ville. Le pack local lyonnais compte des fiches à 4 avis comme à 41 : la '
   'barre y est plus basse qu’à Paris.'),
  ('Travaillez-vous ailleurs qu’à Lyon ?',
   'Oui, partout en France. Nous publions le même type de relevé pour '
   '<a href="/agence-seo/paris">Paris</a> et '
   '<a href="/agence-seo/bordeaux">Bordeaux</a>, et les trois marchés n’ont '
   'presque rien en commun.')],
 'voisins': voisins('audit-geo', 'agence-seo-nantes', 'agence-seo-lille', 'agence-seo-paris'),
 'cend': {
   'h2': 'Et sur votre marché lyonnais, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'lille',
 'parent': 'agence-seo',
 'zone': 'Lille',
 'cible': {'mot': 'consultant seo lille', 'volume': 1860, 'kd': 1,
           'notes': 'agence seo lille, referencement naturel lille, freelance '
                    'seo lille, audit seo lille'},
 'fil': 'Lille',
 'titre': 'Consultant SEO Lille : le marché le plus atomisé',
 'desc': 'Consultant SEO et GEO à Lille. Relevé du 25 décembre 2026 : cinq '
         'indépendants dans le top 10, et des prix affichés dès le titre '
         'Google. Audit gratuit.',
 'kick': 'Relevé du 25 décembre 2026',
 'h1': 'Consultant SEO et GEO à Lille',
 'chapo': 'Lille est le plus atomisé des quatre marchés que nous avons relevés '
          'cette semaine. Cinq des dix premiers résultats sont des sites '
          'personnels au nom d’une personne, un domaine exact s’y classe, et '
          'deux résultats affichent un prix dans leur titre Google. Pour une '
          'entreprise lilloise, cela change la façon de comparer les offres.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Consultant SEO et GEO a Lille. Releve compare des marches lillois, '
         'lyonnais, bordelais et parisien.',
 'service': 'Référencement naturel et référencement IA à Lille',
 'maj': '2026-12-25',
 'blocs': [
  {'note': 'Relevé du 25 décembre 2026',
   'h2': 'À Lille, le marché est atomisé et les prix sont affichés',
   'tete': 'Cinq des dix premiers résultats sur « consultant seo lille » sont '
           'des sites au nom d’une personne, et deux affichent un tarif dans '
           'leur titre Google. Aucune des trois autres villes que nous avons '
           'relevées cette semaine ne fait ça.',
   'tableau': {'entetes': ['Relevé cette semaine', 'Lille', 'Lyon', 'Bordeaux', 'Paris'],
               'lignes': [
                 ['Sites personnels dans le top 10', '<b>5</b>', '2', '0', '0'],
                 ['Prix affiché dans un titre Google', '<b>2</b>', '0', '0', '0'],
                 ['Avis des fiches du pack local', '2 à 17', '4 et 41', '1 et 2', '29 à 84'],
                 ['Sources citées par l’aperçu IA', '9', '8', '8', '10'],
                 ['Difficulté estimée', '<b>1 sur 100</b>', '16', '1', '20']]},
   'fin': ['Un prix affiché dans un titre de résultat est un signal de marché, '
           'pas un détail. Il indique une concurrence qui se joue sur le tarif '
           'autant que sur la méthode, et une clientèle qui compare avant même '
           'de cliquer. C’est confortable quand on cherche un devis rapide, et '
           'trompeur quand on compare deux prestations qui n’ont pas le même '
           'contenu.',
           'La difficulté estimée à 1 sur 100 place Lille au même niveau que '
           'Bordeaux : la place est prenable. Mais la concurrence y est plus '
           'nombreuse et plus dispersée, ce qui rend le pack local d’autant '
           'plus intéressant, avec des fiches à deux avis seulement.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’un consultant SEO ?',
   'tete': 'À Lille plus qu’ailleurs, vous le verrez avant d’avoir demandé : '
           'certains l’affichent dans leur titre Google. Cela ne veut pas dire '
           'que les offres sont comparables, et c’est exactement le piège.',
   'corps': ['Un audit à prix d’appel peut désigner une relecture automatisée '
             'de trente pages ou trois jours d’analyse manuelle. Avant de '
             'comparer deux montants, demandez ce qu’ils recouvrent : combien '
             'de jours, qui les réalise, et ce qui se passe après la remise du '
             'document. Un rapport sans personne pour l’appliquer ne vaut que '
             'ce que vaut votre temps.',
             'Les trois modes de facturation et les quatre éléments qui font '
             'varier un devis sont détaillés sur notre '
             '<a href="/agence-seo">page dédiée au métier</a>. Chez NAZAR, le '
             'chiffrage vient après l’audit gratuit.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Lille',
   'tete': 'Sur un marché atomisé, l’ordre des priorités change. Dépasser dix '
           'indépendants coûte moins cher que de dépasser cinq annuaires '
           'installés, et le pack local se prend à deux avis. Nous commençons '
           'donc par le concret.',
   'pts': ['<b>Dire ce que recouvre votre prix.</b> Sur un marché où deux des '
           'dix premiers résultats affichent un tarif dès le titre Google, '
           'annoncer un montant sans dire ce qu’il contient vous fait comparer '
           'à des offres qui n’ont rien de comparable. C’est le premier levier '
           'à Lille, avant même la fiche d’établissement.'] + METHODE_VILLE},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Les deux reposent sur le même index et les mêmes signaux : un site '
           'mal indexé n’est ni bien classé ni cité. Sur cette requête, '
           'l’aperçu IA retient neuf sources. Neuf places, sans page deux.',
   'corps': ['Une entreprise lilloise bien classée peut être absente de ces '
             'neuf sources sans jamais le savoir, puisque aucun outil ne l’en '
             'avertit. C’est pourquoi nous ne vendons pas le '
             '<a href="/referencement-ia">référencement IA</a> séparément du '
             'SEO : les deux se travaillent avec les mêmes pages.']},

  CONTACT_VILLE],
 'faq': [
  ('C’est quoi un consultant SEO ?',
   'Une personne qui travaille la visibilité d’un site dans les résultats de '
   'recherche, seule plutôt qu’au sein d’une structure. La différence avec une '
   'agence tient au périmètre et à la continuité, pas à la compétence. Le '
   'métier et ses livrables sont détaillés sur notre page consultant GEO.'),
  ('Qui est le meilleur consultant SEO en France ?',
   'Aucun classement objectif n’existe. Sur Lille, deux des dix premiers '
   'résultats sont des annuaires qui vivent de la mise en relation : leur '
   'palmarès reflète leur modèle économique, pas une mesure. Demandez plutôt '
   'à chaque prestataire ce qu’il mesure avant de commencer.'),
  ('Quel est le salaire d’un consultant SEO ?',
   'Cette question est posée par des personnes qui veulent devenir consultant, '
   'pas en recruter un. La grille 2027 de Michael Page situe le spécialiste du '
   'référencement à 42 500 € bruts annuels en moyenne en région parisienne, et '
   'nous détaillons ce chiffre sur notre page nantaise. Si vous cherchez un '
   'prestataire, le sujet utile reste le tarif, traité plus haut.'),
  ('Faut-il un consultant lillois pour se référencer à Lille ?',
   'Non pour le travail, qui se fait à distance sans perte. Oui pour la fiche '
   'd’établissement et les avis, qui demandent une adresse réelle dans la '
   'ville. Le pack local lillois compte une fiche à deux avis : la barre y est '
   'basse.')],
 'voisins': voisins('audit-geo', 'agence-seo-lyon', 'agence-seo-bordeaux', 'agence-seo-nantes'),
 'cend': {
   'h2': 'Et sur votre marché lillois, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'nantes',
 'parent': 'agence-seo',
 'zone': 'Nantes',
 'cible': {'mot': 'consultant seo nantes', 'volume': 1770, 'kd': 5,
           'notes': 'agence seo nantes, agence referencement nantes, '
                    'referencement naturel nantes, freelance seo nantes, '
                    'audit seo nantes, expert seo nantes, seo local nantes'},
 'fil': 'Nantes',
 'titre': 'Consultant SEO Nantes : le marché qui a pris le virage IA',
 'desc': 'Consultant SEO et GEO à Nantes. Relevé du 29 décembre 2026 : cinq '
         'des dix premiers résultats revendiquent déjà le GEO dans leur titre '
         'Google. Audit gratuit.',
 'kick': 'Relevé du 29 décembre 2026',
 'h1': 'Consultant SEO et GEO à Nantes',
 'chapo': 'Nantes est, des cinq marchés que nous avons relevés, celui où le '
          'référencement dans les IA est le plus revendiqué : cinq des dix '
          'premiers résultats portent le mot GEO dans leur titre Google. '
          'La promesse y est donc banale, et c’est précisément ce qui change '
          'la façon de choisir un prestataire nantais.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Consultant SEO et GEO a Nantes. Releve du 29 decembre 2026 : cinq '
         'titres sur dix revendiquent le GEO, contre un a Paris et un a '
         'Bordeaux. Tarifs releves et pack local nantais.',
 'service': 'Référencement naturel et référencement IA à Nantes',
 'maj': '2026-12-29',
 'blocs': [
  {'note': 'Relevé du 29 décembre 2026',
   'h2': 'À Nantes, la moitié de la première page revendique déjà le GEO',
   'tete': 'Sur « agence seo nantes », cinq des dix premiers résultats '
           'annoncent le GEO dès leur titre Google. C’est le double de Lille '
           'et cinq fois Paris, mesuré le même jour sur la même requête d’une '
           'ville à l’autre.',
   'tableau': {'entetes': ['Sur « agence seo [ville] »', 'Nantes', 'Lyon',
                           'Lille', 'Paris', 'Bordeaux'],
               'lignes': [
                 ['Titres citant le GEO dans le top 10',
                  '<b>5</b>', '4', '2', '1', '1'],
                 ['Avis des fiches du pack local',
                  '<b>1 à 115</b>', '3 à 41', '14 à 70', '29 à 84',
                  '1 et 2']]},
   'corps': ['Le mot est donc sur le marché nantais avant d’être sur le marché '
             'parisien, ce qui ne veut pas dire que le travail suit. Une '
             'mention dans un titre coûte dix secondes. Ce qui coûte, c’est de '
             'pouvoir montrer le relevé : quelles questions ont été posées aux '
             'moteurs, quelles entreprises ont été nommées en réponse, et à '
             'partir de quelles pages.',
             'La deuxième ligne du tableau dit autre chose, et elle est '
             'propre à Nantes : les trois fiches du pack local vont de 1 à '
             '115 avis. C’est l’écart le plus large des cinq villes. Une '
             'fiche à un seul avis se classe à côté d’une fiche à cent '
             'quinze, ce qui veut dire que la place ne s’achète pas en '
             'avis ici.',
             'La conséquence pratique pour une entreprise de Nantes est simple. '
             'La question utile n’est plus « faites-vous du GEO », puisque la '
             'moitié de la page répond oui, mais « montrez-moi un relevé que '
             'vous avez produit ».']},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Sur ce marché, la réponse générée par Google ne se contente pas '
           'de citer des prestataires : elle donne leur adresse postale, rue '
           'et code postal, et les situe à Nantes, Saint-Herblain ou '
           'Carquefou. Nous n’avons vu cela sur aucune des quatre autres '
           'villes relevées.',
   'corps': ['Autrement dit, Google ne renvoie plus seulement vers un site, il '
             'recompose une fiche d’entreprise à partir de plusieurs pages. '
             'Les coordonnées affichées ne viennent pas toutes du site du '
             'prestataire, et celui-ci n’a aucun moyen de les corriger '
             'directement. C’est le même mécanisme qui décidera demain si '
             'votre nom apparaît dans cette réponse ou non.',
             'Le nombre de places y est petit, et il varie avec le mot tapé : '
             'dix sources citées sur « agence seo nantes », sept seulement sur '
             '« consultant seo nantes ». Entre les deux requêtes, trois '
             'entreprises disparaissent de la réponse sans que leur '
             'classement, lui, ait bougé. Travailler '
             '<a href="/referencement-ia">la façon dont un modèle choisit ses '
             'sources</a> ne se sépare donc pas du reste : ce sont les mêmes '
             'pages qui servent aux deux.']},

  {'note': 'Choisir',
   'h2': 'Qui est le meilleur consultant SEO ?',
   'tete': 'Aucun classement objectif n’existe, et sur Nantes la question est '
           'brouillée par la structure même de la page : deux des dix premiers '
           'résultats sont des comparateurs qui vivent de la mise en relation, '
           'et un troisième annonce « les 40 meilleurs » d’un coup.',
   'corps': ['Un palmarès publié par un intermédiaire reflète son modèle '
             'économique, pas une mesure. Le relevé nantais le montre bien : '
             'les fiches du pack local vont de 1 à 115 avis selon la requête '
             'tapée, et celles qui sortent sur « consultant seo nantes » en '
             'affichent 26, 29 et 73. Le même marché donne deux classements '
             'différents selon le mot employé.',
             'Un critère local vaut mieux qu’un palmarès national. Demandez à '
             'votre prestataire ce que la réponse générée dit aujourd’hui de '
             'votre secteur à Nantes, et quelles entreprises elle nomme. '
             'Personne ne peut y répondre de mémoire : il faut avoir posé la '
             'question. Les autres critères de choix, ceux qui valent partout, '
             'sont réunis sur notre <a href="/agence-seo">page dédiée au '
             'métier</a>.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’un consultant SEO ?',
   'tete': 'Les fourchettes affichées sur le marché nantais vont de 50 à '
           '150 € de l’heure, ou de 1 000 à 5 000 € par mois pour un suivi '
           'régulier. Un résultat affiche même son prix d’entrée dans son '
           'titre Google, à 390 € l’audit.',
   'tableau': {'entetes': ['Prestation', 'Fourchette affichée'],
               'lignes': [['Taux horaire d’un indépendant', '50 à 150 €'],
                          ['Audit ponctuel', '500 à 2 000 €'],
                          ['Suivi mensuel', '1 000 à 5 000 € par mois']]},
   'fin': ['Ces montants sont ceux que l’aperçu IA de Google affichait le '
           '29 décembre 2026 sur ces deux requêtes, en reprenant les pages des '
           'prestataires qu’il cite. Ce sont des prix annoncés, pas une '
           'moyenne de marché, et nous les donnons comme tels.',
           'Le prix affiché dans un titre Google est un signal de marché, pas '
           'un détail de présentation. Il dit que la concurrence nantaise se '
           'joue aussi sur le tarif, et que les acheteurs comparent avant même '
           'de cliquer. Il dit rarement ce que le montant recouvre : nombre de '
           'jours, qui les réalise, et ce qui suit la remise du document.',
           'L’écart entre 50 et 150 € de l’heure recouvre d’ailleurs deux '
           'métiers différents. Au bas de la fourchette, on achète une '
           'exécution déjà cadrée. En haut, on achète la décision de ce qu’il '
           'faut faire, qui est la partie que personne ne peut sous-traiter à '
           'votre place. Chez NAZAR, le chiffrage vient après l’audit '
           'gratuit.']},

  {'note': 'Le métier',
   'h2': 'Quel est le salaire moyen d’un consultant SEO ?',
   'tete': 'La grille de salaires 2027 de Michael Page situe le spécialiste du '
           'référencement à 42 500 € bruts annuels en moyenne, entre 30 000 et '
           '65 000 € selon le profil. Ce sont des montants de région '
           'parisienne, hors variable.',
   'corps': ['La même grille annonce une décote en région, de l’ordre de 15 à '
             '20 % selon les exemples qu’elle publie. Nous ne transposons pas '
             'ce pourcentage à Nantes, faute de chiffre publié pour les Pays '
             'de la Loire, mais l’ordre de grandeur explique une partie des '
             'écarts de tarif entre un prestataire nantais et un prestataire '
             'parisien.',
             'Cette question est posée par des personnes qui veulent exercer '
             'le métier, pas en recruter un. Si vous cherchez un prestataire, '
             'le chiffre utile est le tarif, traité juste au-dessus. Un point '
             'reste vrai pour un acheteur : un taux journalier couvre bien '
             'plus qu’un salaire, et un tarif très bas se paie en volume de '
             'dossiers traités par la même personne.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Nantes',
   'tete': 'Sur un marché où la promesse GEO est déjà partout, nous commençons '
           'par ce qui se vérifie. Le relevé passe avant la proposition, et il '
           'vous est remis que vous travailliez ensuite avec nous ou non.',
   'pts': ['<b>Vérifier qui Google nomme, pas qui s’annonce.</b> Sur ce '
           'marché, la réponse générée cite dix sources et donne les adresses '
           'postales des prestataires nantais qu’elle retient. Y figurer '
           'demande autre chose qu’une page qui se décrit elle-même : c’est le '
           'premier levier à Nantes.'] + METHODE_VILLE},

  CONTACT_VILLE],
 'faq': [
  ('Faut-il un consultant nantais pour se référencer à Nantes ?',
   'Non pour le travail, qui se fait à distance sans perte. Oui pour la fiche '
   'd’établissement et les avis, qui demandent une adresse réelle dans la '
   'ville. Le pack local nantais compte des fiches à 1 avis comme à 115 selon '
   'la requête, et bien davantage sur un métier de proximité : nous avons '
   'relevé 106, 133 et 375 avis sur « plombier nantes ». Le mécanisme est '
   'détaillé sur notre page consacrée au référencement local.'),
  ('Quels sont les 3 types de SEO ?',
   'Le SEO technique, le SEO éditorial et le SEO hors site. Un site peut être '
   'excellent sur deux et invisible à cause du troisième. Nous les détaillons, '
   'avec le symptôme qui trahit chacun, sur notre page consacrée au métier '
   'd’agence SEO.'),
  ('Le GEO est-il vraiment différent du SEO ?',
   'Les deux partagent l’index et les signaux de qualité, donc une grande '
   'partie du travail est commune. Ce qui change est l’objectif : être classé '
   'd’un côté, être nommé dans un texte généré de l’autre. Sur Nantes, cinq '
   'prestataires sur dix revendiquent les deux ; demandez à voir un relevé '
   'plutôt qu’une mention dans un titre.'),
  ('Travaillez-vous avec des entreprises hors de Nantes ?',
   'Oui, partout en France. Les pages de ville servent à relever un marché, '
   'pas à délimiter un territoire. Nous avons publié le même travail pour '
   'Paris, Lyon, Bordeaux et Lille.')],
 'voisins': voisins('audit-geo', 'agence-seo-toulouse', 'agence-seo-lille',
                    'referencement-ia'),
 'cend': {
   'h2': 'Et sur votre marché nantais, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'toulouse',
 'parent': 'agence-seo',
 'zone': 'Toulouse',
 'cible': {'mot': 'agence seo toulouse', 'volume': 1610, 'kd': 16,
           'notes': 'consultant seo toulouse, referencement naturel toulouse, '
                    'agence referencement toulouse, freelance seo toulouse, '
                    'audit seo toulouse, expert seo toulouse'},
 'fil': 'Toulouse',
 'titre': 'Agence SEO Toulouse : Google répond avec ses fiches',
 'desc': 'Agence SEO et GEO à Toulouse. Relevé du 31 décembre 2026 : neuf des '
         'douze sources de la réponse générée par Google sont des fiches '
         'd’établissement. Audit gratuit.',
 'kick': 'Relevé du 31 décembre 2026',
 'h1': 'Agence SEO et GEO à Toulouse',
 'chapo': 'À Toulouse, Google alimente sa réponse générée avec ses propres '
          'fiches d’établissement plutôt qu’avec des sites : neuf sources sur '
          'douze. Sur dix villes relevées, une seule autre fait de même. '
          'Pour une entreprise toulousaine, cela déplace le travail : la '
          'fiche n’est plus un à-côté du référencement, elle en est l’entrée.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Agence SEO et GEO a Toulouse. Releve du 31 decembre 2026 sur six '
         'villes, complete le 1er janvier sur dix : la reponse generee par '
         'Google y cite des fiches d etablissement, neuf sur douze, comme a '
         'Montpellier et nulle part ailleurs.',
 'service': 'Référencement naturel et référencement IA à Toulouse',
 'maj': '2026-12-31',
 'blocs': [
  {'note': 'Relevé du 31 décembre 2026',
   'h2': 'À Toulouse, Google répond avec ses propres fiches',
   'tete': 'Sur « agence seo toulouse », la réponse générée par Google cite '
           'douze sources, et neuf d’entre elles sont des fiches '
           'd’établissement, pas des pages de sites. Nous avons relevé les '
           'cinq autres villes le même matin : aucune n’en compte une seule.',
   'tableau': {'entetes': ['Requête « agence seo » + ville, le 31 décembre',
                           'Sources citées', 'Dont fiches d’établissement'],
               'lignes': [['Toulouse', '12', '<b>9</b>'],
                          ['Nantes', '10', '0'],
                          ['Bordeaux', '9', '0'],
                          ['Lyon', '8', '0'],
                          ['Lille', 'aucune réponse générée', '0'],
                          ['Paris', 'aucune réponse générée', '0']]},
   'corps': ['Ce n’est pas un détail de présentation. Quand Google puise dans '
             'ses fiches, il cite des entreprises que leur site n’aurait '
             'peut-être jamais fait remonter, et il affiche leur nom sans que '
             'le lecteur ait à cliquer. À l’inverse, une entreprise '
             'toulousaine au site irréprochable mais à la fiche laissée vide '
             'disparaît de cette réponse, tout en restant bien classée juste '
             'en dessous.',
             'Le phénomène ne tient pas à la ville seule, mais au mot '
             'tapé, et c’est là que le relevé devient vraiment utile. Sur '
             '« consultant seo toulouse », la même réponse générée cite '
             'huit sources, et pas une seule fiche d’établissement : rien '
             'que des sites. Le bloc local change lui aussi de visage, '
             'avec trois fiches à 1, 4 et 43 avis au lieu de 36, 37 et 60. '
             'Une entreprise toulousaine visible sur un mot peut être '
             'absente sur l’autre, à quelques lettres près.',
             'Le tableau dit aussi autre chose, et il faut le dire avec '
             'prudence : deux des six villes n’affichaient aucune réponse '
             'générée ce matin, alors que Lille en affichait une il y a deux '
             'jours. Ces encadrés apparaissent et disparaissent. C’est '
             'précisément pour cela que nous relevons à la date, requête par '
             'requête, plutôt que de raisonner sur une moyenne.',
             '<b>Suite du relevé, le 1er janvier 2027.</b> Nous avons repris '
             'la mesure sur dix villes au lieu de six. Toulouse n’est pas un '
             'cas isolé : <a href="/agence-seo/montpellier">Montpellier</a> '
             'donne exactement le même résultat, douze sources dont neuf '
             'fiches. Les huit autres, Nîmes, Perpignan et Marseille '
             'comprises, restent à zéro. Le détail est sur la page '
             'montpelliéraine.']},

  {'note': 'Les deux terrains', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'Sur la plupart des marchés, le référencement local et la citation '
           'par les IA sont deux chantiers distincts. À Toulouse, le relevé '
           'les rapproche : la fiche qui vous fait entrer dans le bloc local '
           'est aussi celle que la réponse générée recopie.',
   'corps': ['Une fiche bien tenue y sert donc deux fois, et une fiche '
             'négligée coûte deux fois. Les trois fiches du bloc local '
             'toulousain affichaient ce matin 36, 37 et 60 avis, toutes notées '
             '5 sur 5 : la barre est basse en volume mais haute en exigence, '
             'et elle se franchit en quelques mois de travail régulier.',
             'Le mécanisme du bloc local, ses trois places et les trois '
             'facteurs que Google publie sont détaillés sur notre page '
             '<a href="/agence-seo-local">consacrée au référencement de '
             'proximité</a>. Ce qui est propre à Toulouse, c’est que ce '
             'travail y produit aussi de la citation, ce que nous n’avons '
             'mesuré nulle part ailleurs.']},

  {'note': 'Choisir',
   'h2': 'Quelle est la meilleure agence SEO à Toulouse ?',
   'tete': 'Aucun classement objectif n’existe, et Toulouse est le marché où '
           'la question est la plus encombrée des six : sur « consultant seo '
           'toulouse », cinq des dix premiers résultats sont des palmarès ou '
           'des annuaires qui prétendent y répondre.',
   'corps': ['Un classement publié par un intermédiaire reflète son modèle '
             'économique, pas une mesure. Deux résultats affichent en revanche '
             'une information vérifiable dès le titre Google : un audit à '
             'partir de 590 € HT pour l’un, dès 390 € pour l’autre. C’est '
             'rare, et c’est plus utile qu’un rang, à condition de demander ce '
             'que le montant recouvre.',
             'Le critère qui tranche sur ce marché tient en une question, et '
             'elle découle du relevé : que dit aujourd’hui la réponse générée '
             'de Google sur mon métier à Toulouse, et quelles entreprises y '
             'sont nommées. Personne n’y répond de mémoire. Il faut avoir posé '
             'la question, et accepter de montrer le résultat.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Toulouse',
   'tete': 'L’ordre des priorités change ici, parce que la fiche '
           'd’établissement pèse sur les deux terrains à la fois. Nous '
           'commençons donc par elle, puis nous revenons au site.',
   'pts': ['<b>Traiter la fiche comme une page du site.</b> Sur ce marché, '
           'neuf des douze sources de la réponse générée sont des fiches '
           'd’établissement. Catégorie, services décrits un par un, zone '
           'desservie, avis répondus : ce qui y est écrit se retrouve dans la '
           'réponse que lit votre prospect. C’est le premier levier à '
           'Toulouse.'] + METHODE_VILLE},

  CONTACT_VILLE],
 'faq': [
  ('C’est quoi une agence SEO ?',
   'Une entreprise qui travaille la visibilité d’un site dans les résultats '
   'non payants des moteurs, par le contenu, la technique et la réputation. '
   'Elle ne paie pas cette place, elle la gagne. Le métier est détaillé sur '
   'notre page consacrée à l’agence SEO.'),
  ('Quel est le tarif d’une agence SEO ?',
   'Il n’existe pas de prix de marché. À Toulouse, deux prestataires '
   'affichent toutefois leur prix d’entrée dès le titre Google, à 590 € HT et '
   '390 € l’audit, ce qui donne un ordre de grandeur. Le chiffrage dépend du '
   'nombre de pages, de l’état technique de départ et de la concurrence.'),
  ('Quels sont les 3 types de SEO ?',
   'Le SEO technique, le SEO éditorial et le SEO hors site. À Toulouse '
   's’ajoute un quatrième objet qui n’est pas sur le site : la fiche '
   'd’établissement, que la réponse générée de Google recopie directement.'),
  ('Faut-il une agence toulousaine pour se référencer à Toulouse ?',
   'Non pour le travail, qui se fait à distance sans perte. Oui pour la fiche '
   'd’établissement et les avis, qui demandent une adresse réelle dans la '
   'ville. Les trois fiches du bloc local toulousain affichaient 36, 37 et 60 '
   'avis au moment du relevé.')],
 'voisins': voisins('audit-geo', 'agence-seo-local', 'agence-seo-nantes',
                    'agence-seo-bordeaux'),
 'cend': {
   'h2': 'Et sur votre marché toulousain, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'montpellier',
 'parent': 'agence-seo',
 'zone': 'Montpellier',
 'cible': {'mot': 'agence seo montpellier', 'volume': 1700, 'kd': 3,
           'notes': 'consultant seo montpellier, freelance seo montpellier, '
                    'agence referencement montpellier, referencement naturel '
                    'montpellier, audit seo montpellier, expert seo '
                    'montpellier'},
 'fil': 'Montpellier',
 'titre': 'Agence SEO Montpellier : deux villes sur dix',
 'desc': 'Agence SEO et GEO à Montpellier. Relevé du 1er janvier 2027 : '
         'Google y cite ses propres fiches d’établissement, neuf sources sur '
         'douze. Audit gratuit.',
 'kick': 'Relevé du 1er janvier 2027',
 'h1': 'Agence SEO et GEO à Montpellier',
 'chapo': 'Nous avons relevé dix villes françaises le même matin. Sur huit '
          'd’entre elles, la réponse générée par Google s’appuie sur des '
          'sites. Sur deux, Montpellier et Toulouse, elle s’appuie d’abord '
          'sur des fiches d’établissement. Pour une entreprise montpelliéraine, '
          'cela déplace le centre de gravité du travail.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.85',
 'llms': 'Agence SEO et GEO a Montpellier. Releve du 1er janvier 2027 sur dix '
         'villes : Montpellier et Toulouse sont les deux seules ou la reponse '
         'generee de Google cite des fiches d etablissement, neuf sur douze.',
 'service': 'Référencement naturel et référencement IA à Montpellier',
 'maj': '2027-01-01',
 'blocs': [
  {'note': 'Relevé du 1er janvier 2027',
   'h2': 'Deux villes sur dix, et Montpellier en fait partie',
   'tete': 'Sur « agence seo montpellier », la réponse générée par Google cite '
           'douze sources, dont neuf fiches d’établissement. Nous avons posé '
           'la même question pour neuf autres villes dans la matinée : une '
           'seule autre donne ce résultat.',
   'tableau': {'entetes': ['Requête « agence seo » + ville, le 1er janvier',
                           'Sources citées', 'Dont fiches d’établissement'],
               'lignes': [['Montpellier', '12', '<b>9</b>'],
                          ['Toulouse', '12', '<b>9</b>'],
                          ['Perpignan', '11', '0'],
                          ['Lille', '10', '0'],
                          ['Nantes', '10', '0'],
                          ['Nîmes', '9', '0'],
                          ['Marseille', '9', '0'],
                          ['Lyon', '9', '0'],
                          ['Bordeaux', '9', '0'],
                          ['Paris', 'aucune réponse générée', '0']]},
   'corps': ['Trois hypothèses tombent d’elles-mêmes à la lecture du tableau. '
             'Ce n’est pas régional : Nîmes et Perpignan sont en Occitanie et '
             'n’affichent aucune fiche. Ce n’est pas une affaire de taille : '
             'Marseille, Lyon et Paris sont plus grandes et n’en affichent pas '
             'davantage. Ce n’est pas non plus propre à Toulouse, comme notre '
             '<a href="/agence-seo/toulouse">relevé toulousain de la veille</a> '
             'pouvait le laisser croire sur six villes.',
             'Le paradoxe montpelliérain tient en deux chiffres. Neuf des '
             'douze sources de la réponse générée sont des fiches, donc '
             'Google fait déjà du référencement génératif sur cette ville. '
             'Et un seul des dix premiers résultats mentionne le GEO ou les '
             'IA dans son titre, contre six à Nantes et quatre à Lyon. Le '
             'marché local n’a pas encore nommé ce que le moteur fait déjà.',
             'Pour une entreprise de Montpellier, c’est une fenêtre plutôt '
             'qu’un problème : la difficulté estimée y est de 3 sur 100, et '
             'la marche à franchir se situe sur un objet, la fiche, que '
             'presque personne ne présente encore comme un levier de '
             'citation.',
             'Le seul lien qui tienne dans ces dix mesures est le nombre de '
             'sources : les deux villes qui en comptent douze sont précisément '
             'les deux qui citent des fiches. Quand la réponse s’allonge, '
             'Google la complète avec son propre annuaire. Nous le présentons '
             'comme ce que c’est, une observation sur dix villes un matin '
             'donné, pas une règle.']},

  {'note': 'Ce que ça change', 'sombre': True,
   'h2': 'Référencement Google et visibilité IA : les deux à la fois',
   'tete': 'À Montpellier, la fiche d’établissement ouvre deux portes au lieu '
           'd’une : le bloc local, et la réponse générée qui le surplombe. '
           'Une fiche négligée ferme donc les deux, et un site irréprochable '
           'n’en rouvre qu’une.',
   'corps': ['Le relevé montpelliérain montre une chose que nous n’avons vue '
             'dans aucune autre ville : une même fiche apparaît dans les deux '
             'blocs locaux, celui de la recherche d’agence et celui de la '
             'recherche de consultant, avec 136 avis. Toutes les autres fiches '
             'des deux blocs changent d’un mot à l’autre, de 11 à 208 avis. '
             'Une seule tient les deux portes.',
             'C’est la démonstration la plus nette que nous ayons relevée de '
             'ce que produit une fiche réellement tenue, par opposition à une '
             'fiche créée puis laissée en l’état. Le mécanisme du bloc local, '
             'ses trois places et les trois facteurs publiés par Google sont '
             'détaillés sur notre page <a href="/agence-seo-local">consacrée '
             'au référencement de proximité</a>.']},

  {'note': 'Choisir',
   'h2': 'Quelle est la meilleure agence SEO ?',
   'tete': 'Aucun classement objectif n’existe, et sur Montpellier trois des '
           'dix premiers résultats sont des comparateurs ou des annuaires qui '
           'prétendent le fournir. Un palmarès publié par un intermédiaire '
           'reflète son modèle économique, pas une mesure.',
   'corps': ['Un critère vérifiable vaut mieux qu’un rang, et le relevé en '
             'fournit un qui est propre à cette ville : demandez à votre '
             'prestataire ce que la réponse générée de Google dit aujourd’hui '
             'de votre métier à Montpellier, et d’où elle tire ses sources. '
             'S’il ignore que neuf d’entre elles sont des fiches '
             'd’établissement, il travaillera sur le mauvais objet.',
             'Deux autres questions trient le reste : ce qui sera mesuré avant '
             'que la première ligne ne soit écrite, et qui garde la main sur '
             'l’hébergement, le nom de domaine et la Search Console. Les '
             'critères qui valent partout sont réunis sur notre '
             '<a href="/agence-seo">page dédiée au métier</a>.']},

  {'note': 'Notre travail', 'sombre': True,
   'h2': 'Ce que nous faisons pour les entreprises de Montpellier',
   'tete': 'L’ordre des priorités suit le relevé. Ici la fiche passe avant le '
           'site, non par principe mais parce que c’est elle que la réponse '
           'générée recopie.',
   'pts': ['<b>Faire de la fiche une source citable.</b> Sur ce marché, neuf '
           'des douze sources de la réponse générée sont des fiches '
           'd’établissement. Services décrits un par un, zone desservie, avis '
           'répondus, photos datées : ce qui y est écrit se retrouve mot pour '
           'mot dans la réponse que lit votre prospect. C’est le premier '
           'levier à Montpellier.'] + METHODE_VILLE},

  CONTACT_VILLE],
 'faq': [
  ('C’est quoi une agence SEO ?',
   'Une entreprise qui travaille la visibilité d’un site dans les résultats '
   'non payants des moteurs, par le contenu, la technique et la réputation. '
   'À Montpellier s’ajoute un objet qui n’est pas sur le site, la fiche '
   'd’établissement, que la réponse générée de Google cite directement.'),
  ('Quel est le tarif d’une agence SEO ?',
   'Il n’existe pas de prix de marché. À Montpellier, un prestataire affiche '
   'son prix d’entrée dès le titre Google, à 390 € l’audit, ce qui donne un '
   'ordre de grandeur sans dire ce qu’il recouvre. Le chiffrage dépend du '
   'nombre de pages, de l’état technique de départ et de la concurrence.'),
  ('Quel est le salaire moyen d’un consultant SEO ?',
   'La grille 2027 de Michael Page situe le spécialiste du référencement à '
   '42 500 € bruts annuels en moyenne, de 30 000 à 65 000 €, en région '
   'parisienne et hors variable. La même grille annonce une décote en région. '
   'Si vous cherchez un prestataire, le chiffre utile reste le tarif.'),
  ('Faut-il une agence montpelliéraine pour se référencer à Montpellier ?',
   'Non pour le travail, qui se fait à distance sans perte. Oui pour la fiche '
   'd’établissement et les avis, qui demandent une adresse réelle dans la '
   'ville. Les fiches des blocs locaux montpelliérains affichaient de 11 à 208 '
   'avis au moment du relevé.')],
 'voisins': voisins('audit-geo', 'agence-seo-toulouse', 'agence-seo-local',
                    'agence-seo-nantes'),
 'cend': {
   'h2': 'Et sur votre marché montpelliérain, qui est cité ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'agence-seo-wordpress',
 'cible': {'mot': 'agence seo wordpress', 'volume': 1430, 'kd': 0,
           'notes': 'consultant seo wordpress, expert seo wordpress, '
                    'freelance seo wordpress, wordpress seo consulting'},
 'fil': 'Agence SEO WordPress',
 'titre': 'Agence SEO WordPress : référencement Google et IA',
 'desc': 'Agence SEO WordPress : ce qu’un plugin fait, ce qu’il ne fait pas, '
         'les tarifs relevés et la visibilité dans les IA. Audit gratuit en '
         '9 minutes.',
 'kick': 'Relevé du 28 décembre 2026',
 'h1': 'Agence SEO WordPress : le plugin ne fait pas le référencement',
 'chapo': 'WordPress est le terrain le mieux outillé du web pour le '
          'référencement, et c’est précisément ce qui trompe. Les extensions '
          'remplissent les balises, pas les réponses. NAZAR travaille les deux '
          'terrains sur un site WordPress : la position dans Google, et la '
          'citation dans ChatGPT, Gemini et les aperçus IA.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.8',
 'llms': 'Agence SEO WordPress : role reel des extensions, releve de la SERP '
         'et de l apercu IA du 28 decembre 2026, tarifs affiches, et ce que '
         'WordPress change pour la citation par les moteurs generatifs.',
 'service': 'Référencement naturel et référencement IA sur WordPress',
 'maj': '2026-12-28',
 'blocs': [
  {'note': 'L’essentiel',
   'h2': 'Agence SEO WordPress : l’essentiel en une minute',
   'tete': 'Une agence SEO WordPress travaille le référencement d’un site bâti '
           'sur ce CMS : la structure du thème, la vitesse, l’indexation, le '
           'contenu et les liens entrants. Elle ne se distingue pas d’une '
           'agence SEO par la méthode, mais par ce qu’elle connaît du terrain, '
           'des extensions, des constructeurs de pages et des migrations.',
   'pts': ['<b>L’extension ne référence rien.</b> Elle expose des champs et '
           'produit un plan de site. Ce que vous écrivez dedans, elle ne le '
           'décide pas, et aucun réglage ne compense une page qui ne répond à '
           'aucune question.',
           '<b>Le thème et le constructeur pèsent lourd.</b> Un site monté '
           'avec un constructeur visuel génère souvent dix fois le balisage '
           'nécessaire. C’est l’un des rares endroits où un gain de vitesse '
           'se voit encore dans les positions.',
           '<b>WordPress est un atout pour les IA.</b> Les extensions '
           'produisent déjà des données structurées et un plan de site propre, '
           'les deux signaux que les moteurs génératifs lisent le plus '
           'facilement. Encore faut-il qu’il y ait du contenu derrière.']},

  {'note': 'Définition',
   'h2': 'C’est quoi SEO WordPress ?',
   'tete': 'Le SEO WordPress est le référencement naturel appliqué aux '
           'particularités de ce système : ses URL, ses catégories et '
           'étiquettes, ses extensions, ses thèmes et sa façon de générer les '
           'pages. Le but reste le même que partout ailleurs, apparaître sur '
           'les requêtes de vos acheteurs sans payer la place.',
   'corps': ['La spécificité est réelle, mais elle se niche ailleurs que là où '
             'on la cherche. WordPress crée par défaut une page pour chaque '
             'catégorie, chaque étiquette, chaque auteur et chaque date. Sur '
             'un site de cinquante articles, cela fait vite plusieurs centaines '
             'd’adresses qui répètent les mêmes extraits et qui diluent '
             'l’exploration. C’est le premier nettoyage que nous faisons.',
             'La deuxième spécificité est la facilité même. Publier est si '
             'simple qu’on publie trop, et deux pages finissent par viser la '
             'même question. Elles ne s’additionnent pas, elles se '
             'neutralisent. Nous le vérifions avant d’écrire la moindre ligne, '
             'et c’est aussi vrai sur les autres terrains que nous travaillons, '
             'comme <a href="/agence-seo">ce que fait une agence SEO au '
             'quotidien</a>.']},

  {'note': 'Méthode', 'sombre': True,
   'h2': 'Comment ça fonctionne, étape par étape',
   'tete': 'Quatre étapes propres à ce CMS, avant toute production de contenu. '
           'Elles ne remplacent pas la méthode générale du référencement : '
           'elles traitent ce que WordPress fabrique tout seul et que personne '
           'n’a demandé.',
   'etapes': [
     {'t': 'Inventorier ce que WordPress a généré seul', 'part': '100%',
      'cle': True, 'ici': 'Avant de toucher au contenu',
      'd': 'Archives de catégories, d’étiquettes, d’auteurs et de dates, pages '
           'de pièces jointes, résultats de recherche interne. Un site de '
           'cinquante articles en compte souvent plusieurs centaines, toutes '
           'faites des mêmes extraits.'},
     {'t': 'Fermer ce qui double le contenu', 'part': '72%',
      'd': 'Les archives sans valeur passent en noindex, les pages de pièces '
           'jointes sont redirigées vers l’article, le plan de site est réduit '
           'aux pages qui méritent une visite. Le budget d’exploration cesse '
           'de se perdre.'},
     {'t': 'Alléger le thème et le constructeur', 'part': '48%',
      'd': 'Un constructeur visuel produit souvent dix fois le balisage utile, '
           'et chaque extension ajoute ses scripts. C’est l’un des rares '
           'terrains où un gain de vitesse se voit encore dans les positions.'},
     {'t': 'Vérifier ce que l’extension produit vraiment', 'part': '30%',
      'd': 'Données structurées réellement émises, plan de site à jour, '
           'balises de titre non tronquées. Un réglage coché dans '
           'l’administration ne garantit pas que la page le porte.'}],
   'fin': ['Nous détaillons ailleurs <a href="/referencement-ia">la façon dont '
           'un modèle choisit ses sources</a> : c’est ce qui gouverne l’étape '
           'trois, et c’est la raison pour laquelle nous n’écrivons jamais '
           'avant d’avoir relevé.']},

  {'note': 'Outils',
   'h2': 'Quel est le meilleur outil SEO pour WordPress ?',
   'tete': 'Il n’y en a pas un seul, et les quatre principaux font le même '
           'travail de base. Yoast SEO reste de loin le plus installé, Rank '
           'Math le plus complet en version gratuite, All in One SEO et '
           'SEOPress les deux alternatives sérieuses. Le choix pèse moins que '
           'ce que vous mettez dedans.',
   'tableau': {'entetes': ['Extension', 'Installations actives',
                           'Dernière mise à jour'],
               'lignes': [['Yoast SEO', 'plus de 10 000 000', '14/12/2026'],
                          ['Rank Math', 'plus de 4 000 000', '14/12/2026'],
                          ['All in One SEO', 'plus de 2 000 000', '17/12/2026'],
                          ['SEOPress', 'plus de 300 000', '18/12/2026'],
                          ['Website LLMs.txt', 'plus de 50 000', '01/12/2026']]},
   'fin': ['Chiffres lus le 28 décembre 2026 dans le <a href='
           '"https://fr.wordpress.org/plugins/" rel="nofollow">répertoire '
           'officiel des extensions WordPress</a>, qui publie ces compteurs '
           'par paliers.',
           'Une chose a changé cette année, et elle se lit dans les noms '
           'eux-mêmes : les quatre extensions ci-dessus portent désormais la '
           'mention « AI » dans leur intitulé officiel. Une cinquième, dont le '
           'seul rôle est de générer un fichier <a href="/blog/llms-txt">'
           'llms.txt</a>, dépasse les cinquante mille installations. '
           'L’écosystème WordPress a pris le virage avant beaucoup '
           'd’annonceurs.']},

  {'note': 'Ce qui change',
   'h2': 'Ce que ça change pour une entreprise',
   'tete': 'Deux choses : la part des clics que vous ne verrez jamais, et la '
           'part des réponses où votre nom n’apparaît pas. La première se lit '
           'dans la Search Console, la seconde ne se lit nulle part tant que '
           'personne ne l’a relevée.',
   'corps': ['Sur la requête qui a servi à construire cette page, Google '
             'affichait le 28 décembre 2026 un aperçu généré au-dessus des '
             'résultats, nourri par dix sources. Les neuf premiers résultats '
             'naturels étaient tous des pages d’agences spécialisées '
             'WordPress. Aucune publicité, aucun pack local. Autrement dit, '
             'sur ce marché, la bataille ne se joue plus sur la place mais sur '
             'la citation : dix pages se partagent le haut de l’écran, et une '
             'seule d’entre elles est lue par celui qui ne déroule pas.',
             'C’est exactement le problème que nous mesurons. Être bien classé '
             'et ne pas être cité est devenu un cas courant, et l’inverse '
             'existe aussi : des entreprises nommées dans <a '
             'href="/blog/ai-overview">l’encadré que Google affiche au-dessus '
             'des résultats</a> sans figurer dans les dix premiers liens.']},

  {'note': 'Choisir',
   'h2': 'Quelle est la meilleure agence SEO ?',
   'tete': 'Aucun classement objectif n’existe, et les palmarès qui circulent '
           'sont presque tous rédigés par des agences qui s’y placent. Un '
           'critère vérifiable vaut mieux qu’un rang : demandez ce qui sera '
           'mesuré avant que le premier texte ne soit écrit.',
   'corps': ['Sur une recherche d’agence WordPress, les dix premières places '
             'sont tenues par des pages d’agences qui se décrivent '
             'elles-mêmes, et l’aperçu IA de Google les reprend sans les '
             'départager : il liste les acteurs repérés et renvoie la décision '
             'au lecteur. C’est une information en soi. Personne n’arbitre à '
             'votre place, et le moteur non plus.',
             'Trois questions suffisent à trier. Que mesurez-vous avant de '
             'commencer, et me le livrez-vous. Qui garde la main sur '
             'l’hébergement, le nom de domaine et la Search Console. Et que '
             'répondez-vous aujourd’hui aux questions d’achat de mon secteur '
             'dans ChatGPT. Si la troisième surprend votre interlocuteur, vous '
             'savez sur quel terrain il ne vous accompagnera pas.']},

  {'note': 'Budget',
   'h2': 'Quel est le tarif d’une agence SEO ?',
   'tete': 'Il n’y a pas de prix de marché, mais il y a des fourchettes '
           'affichées. Elles vont de quelques centaines d’euros par mois pour '
           'une offre packagée à plusieurs milliers pour un catalogue '
           'e-commerce disputé, et l’écart tient au périmètre, pas à la '
           'qualité de l’agence.',
   'tableau': {'entetes': ['Prestation', 'Fourchette affichée'],
               'lignes': [['Audit ponctuel', '500 à 2 000 €'],
                          ['Forfait mensuel PME', '500 à 2 000 € par mois'],
                          ['Projet délimité', '1 000 à 5 000 €'],
                          ['Périmètre lourd, multi-leviers',
                           '2 500 à 6 000 € par mois']]},
   'fin': ['Ces fourchettes sont celles que l’aperçu IA de Google affichait le '
           '28 décembre 2026 sur cette requête, en reprenant les pages '
           'd’agences qu’il cite. Ce sont des prix annoncés par des '
           'prestataires, pas une moyenne de marché, et nous les donnons comme '
           'tels.',
           'Nos propres tarifs : [tarifs NAZAR à publier].',
           'Ce qui fait varier un devis, en revanche, se résume à trois '
           'choses : le nombre de pages à traiter, l’état de la base technique '
           'au départ, et la concurrence sur les requêtes visées. Une agence '
           'qui chiffre avant d’avoir regardé les trois chiffre au hasard.']},

  {'note': 'Nous joindre', 'sombre': True,
   'h2': 'Parler à un consultant',
   'tete': 'Nos locaux sont au 10 rue de Penthièvre, à Paris, et nous '
           'travaillons partout en France à distance. Le premier échange ne '
           'coûte rien et ne vous engage à rien.',
   'corps': ['Appelez-nous au 07 43 39 25 74, ou demandez l’audit gratuit. '
             'Nous posons les questions d’achat de votre secteur aux moteurs, '
             'nous relevons qui est nommé, et nous regardons votre site '
             'WordPress pendant ce temps-là : extensions en place, pages de '
             'catégories ouvertes, données structurées réellement produites. '
             'Le relevé se fait devant vous, en neuf minutes, et vous repartez '
             'avec, que nous travaillions ensemble ou non. Le détail est sur '
             'la page <a href="/audit-geo">audit GEO</a>.']}],
 'faq': [
  ('Faut-il refaire son site pour améliorer son référencement ?',
   'Rarement. Une refonte mal préparée fait perdre des positions acquises, par '
   'les redirections oubliées et les URL qui changent. Dans la plupart des cas '
   'il vaut mieux corriger la base existante, et ne refondre que si le thème '
   'ou le constructeur rendent le site structurellement lent.'),
  ('Yoast SEO ou Rank Math ?',
   'Les deux font le travail de base. Rank Math offre plus de fonctions dans '
   'sa version gratuite, Yoast SEO est plus installé donc mieux documenté et '
   'mieux pris en charge par les développeurs de thèmes. Changer d’extension '
   'n’améliore aucune position par soi-même : la migration des réglages en '
   'fait perdre plus souvent qu’elle n’en gagne.'),
  ('WooCommerce change-t-il quelque chose ?',
   'Oui, sur le volume. Une boutique génère des pages de variations, de '
   'filtres et de recherche interne qui se comptent par milliers et qui '
   'épuisent le budget d’exploration. C’est le cas où le travail technique '
   'pèse le plus lourd dans le résultat.'),
  ('Une extension suffit-elle à être cité par ChatGPT ?',
   'Non. Les extensions produisent les données structurées et le plan de site '
   'que les moteurs génératifs lisent volontiers, mais un modèle cite une '
   'source parce qu’elle répond à la question, pas parce qu’elle est bien '
   'balisée. Le balisage ouvre la porte, le contenu fait entrer.'),
  ('Travaillez-vous aussi les sites qui ne sont pas sous WordPress ?',
   'Oui. La méthode ne dépend pas du CMS : relever, réparer, écrire, mesurer. '
   'WordPress rend simplement les deux premières étapes plus rapides, parce '
   'que les outils existent déjà et qu’il n’y a rien à développer.')],
 'voisins': voisins('audit-geo', 'agence-seo', 'referencement-ia', 'llms-txt'),
 'cend': {
   'h2': 'Et votre site WordPress, que répondent Google et les IA ?',
   'p': 'Nous posons vos questions devant vous, en direct, et vous repartez '
        'avec le relevé. L’audit est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'agence-seo-local',
 'cible': {'mot': 'agence seo local', 'volume': 1490, 'kd': 6,
           'notes': 'consultant seo local, expert seo local, freelance seo '
                    'local, agence referencement local, referencement de '
                    'proximite'},
 'fil': 'Agence SEO local',
 'titre': 'Agence SEO local : trois places à prendre sur Google',
 'desc': 'Agence SEO local : le pack Google ne compte que trois places, et le '
         'prix d’entrée se mesure en centaines d’avis. Relevé du 30 décembre '
         '2026. Audit gratuit.',
 'kick': 'Relevé du 30 décembre 2026',
 'h1': 'Agence SEO local : trois places, et tout le reste en dessous',
 'chapo': 'Le référencement local décide de qui apparaît quand quelqu’un '
          'cherche un prestataire près de chez lui. Google n’y affiche que '
          'trois établissements avant les premiers liens, et nous avons '
          'mesuré ce que coûte l’entrée dans ces trois places. NAZAR travaille '
          'ce terrain comme les autres : avec un relevé avant une '
          'proposition.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.8',
 'llms': 'Agence SEO local : ce qu est le referencement local, les trois '
         'facteurs officiels de Google, et le releve du 30 decembre 2026 sur '
         'le nombre d avis des fiches qui occupent le pack local.',
 'service': 'Référencement local et référencement IA',
 'maj': '2026-12-30',
 'blocs': [
  {'note': 'L’essentiel',
   'h2': 'Agence SEO local : l’essentiel en une minute',
   'tete': 'Une agence SEO local travaille la visibilité d’une entreprise sur '
           'les recherches qui comportent une intention de proximité. L’objet '
           'principal n’est pas le site mais la fiche d’établissement, et la '
           'place à prendre n’est pas la première page : c’est l’encadré de '
           'trois établissements qui s’affiche avant elle.',
   'pts': ['<b>Trois places, pas dix.</b> Le bloc local de Google affiche '
           'trois fiches. Les suivantes sont derrière un bouton que la '
           'plupart des visiteurs ne touchent pas. La concurrence y est donc '
           'beaucoup plus dure que le nombre de résultats ne le laisse croire.',
           '<b>Ce n’est pas le même travail que le SEO classique.</b> Un site '
           'parfait ne fait pas entrer dans le bloc local, et une fiche bien '
           'tenue ne classe pas les pages du site. Les deux se renforcent, '
           'mais ils ne se remplacent pas.',
           '<b>Les avis sont une monnaie, pas une décoration.</b> Sur les '
           'trois requêtes de métier que nous avons relevées, les fiches '
           'affichées comptaient de 26 à 634 avis. Le détail est plus bas.']},

  {'note': 'Définition',
   'h2': 'C’est quoi un SEO local ?',
   'tete': 'C’est le référencement des recherches où la position de '
           'l’internaute compte : « plombier nantes », mais aussi « plombier » '
           'tapé depuis un téléphone. Google y répond avec une carte et trois '
           'établissements, avant les résultats habituels.',
   'corps': ['Google publie lui-même les trois facteurs qui décident de ce '
             'classement, et il n’y en a pas d’autre officiel : la '
             '<b>pertinence</b> de la fiche par rapport à la recherche, la '
             '<b>distance</b> entre l’internaute et l’établissement, et la '
             '<b>proéminence</b>, c’est-à-dire la notoriété de l’entreprise '
             'telle qu’elle se lit en ligne. C’est écrit dans son '
             '<a href="https://support.google.com/business/answer/7091?hl=fr" '
             'rel="nofollow">aide officielle sur le classement local</a>.',
             'Les intitulés varient, le métier non. Agence SEO local, '
             'consultant SEO local, expert SEO local ou freelance SEO '
             'local désignent le même travail : la fiche, les avis, les '
             'citations et les pages de zone. Ce qui change est le '
             'périmètre et la continuité, pas la compétence. Une agence de '
             'référencement local réunit plusieurs métiers, un indépendant '
             'intervient seul et souvent en appui d’une équipe interne.',
             'Des trois, un seul se travaille vraiment. La distance ne se '
             'négocie pas, la pertinence se règle en une après-midi en '
             'remplissant correctement la fiche. Reste la proéminence, qui se '
             'construit sur des mois : avis, citations du nom et de l’adresse '
             'sur d’autres sites, pages du site qui parlent réellement de la '
             'zone servie.']},

  {'note': 'Relevé du 30 décembre 2026',
   'h2': 'Trois places, et un prix d’entrée en centaines d’avis',
   'tete': 'Nous avons relevé trois recherches de métier dans trois villes '
           'différentes. Dans les trois cas, Google affiche exactement trois '
           'fiches, et les comptes d’avis se chiffrent en centaines.',
   'tableau': {'entetes': ['Recherche relevée', 'Fiches affichées',
                           'Avis des trois fiches'],
               'lignes': [['plombier nantes', '3', '106, 133 et 375'],
                          ['serrurier bordeaux', '3', '26, 515 et 634'],
                          ['cabinet comptable lille', '3', '146, 208 et 386']]},
   'corps': ['Le lien avec la citation par les IA n’est pas théorique : à '
             'Toulouse, neuf des douze sources de la réponse générée par '
             'Google sont des fiches d’établissement, et nous en avons '
             'fait <a href="/agence-seo/toulouse">le relevé détaillé</a>.',
             'Le contraste avec notre propre secteur est frappant. Sur '
             '« agence seo nantes », relevé la veille, deux des trois '
             'fiches du bloc local affichaient 115 et 1 avis, la troisième '
             'n’en affichait aucun. Sur un métier de proximité, la barre '
             'est tout autre. Autrement dit, la '
             'difficulté annoncée par les outils pour un mot-clé ne dit rien '
             'de la difficulté du bloc local, qui se joue ailleurs.',
             'Une exception apparaît dans le tableau et elle est instructive : '
             'une fiche à 26 avis tient la troisième place à Bordeaux, à côté '
             'de deux fiches à plus de cinq cents. La distance et la '
             'pertinence ont donc compensé la proéminence. C’est exactement ce '
             'que le relevé sert à repérer, et ce qu’aucune moyenne ne montre.']},

  {'note': 'Méthode', 'sombre': True,
   'h2': 'Comment ça fonctionne, étape par étape',
   'tete': 'Quatre étapes, dans cet ordre, parce que chacune conditionne la '
           'suivante. Les deux premières se font en quelques jours, les deux '
           'dernières demandent des mois.',
   'etapes': [
     {'t': 'Remplir la fiche jusqu’au bout', 'part': '100%',
      'cle': True, 'ici': 'Le plus rentable, et le plus négligé',
      'd': 'Catégorie principale exacte, horaires, zone desservie, services '
           'décrits un par un, photos datées. Une fiche incomplète est écartée '
           'sur des recherches qu’elle mériterait.'},
     {'t': 'Rendre l’adresse identique partout', 'part': '70%',
      'd': 'Nom, adresse et téléphone doivent être écrits de la même façon sur '
           'le site, les annuaires et les réseaux. Une rue abrégée ici et '
           'écrite en entier là suffit à brouiller le rapprochement.'},
     {'t': 'Faire entrer les avis dans la routine', 'part': '45%',
      'd': 'Pas une campagne, une habitude : une demande après chaque '
           'prestation, et une réponse à chaque avis. Les comptes relevés '
           'plus haut ne se rattrapent pas en un trimestre.'},
     {'t': 'Écrire les pages de zone qui méritent d’exister', 'part': '25%',
      'd': 'Une page par zone réellement servie, avec ce qui y est '
           'spécifique. Dupliquer la même page en changeant le nom de la '
           'commune ne produit rien, et finit par ne plus être indexé.'}],
   'fin': ['La quatrième étape est celle qui dérape le plus souvent. Nous '
           'écrivons nos propres pages de ville sur ce principe, et chacune '
           'part d’un relevé fait le jour même : celle de '
           '<a href="/agence-seo/nantes">Nantes</a> et celle de '
           '<a href="/agence-seo/bordeaux">Bordeaux</a> ne disent pas la même '
           'chose, parce que les deux marchés ne se ressemblent pas.']},

  {'note': 'Ce qui change',
   'h2': 'Ce que ça change pour une entreprise',
   'tete': 'Le bloc local n’est plus le seul encadré à occuper le haut de '
           'l’écran. Sur les trois recherches de métier que nous avons '
           'relevées, Google affichait aussi une réponse générée, appuyée sur '
           'cinq à six sources.',
   'corps': ['Une entreprise peut donc être dans les trois fiches et absente '
             'de la réponse générée juste au-dessus, ou l’inverse. Ce sont '
             'deux portes différentes, alimentées par des signaux différents, '
             'et aucun tableau de bord ne vous prévient quand la seconde se '
             'ferme.',
             'Détail relevé le même jour, et qui dit quelque chose du sujet : '
             'sur la recherche « agence seo local » elle-même, Google '
             'n’affichait aucune réponse générée. Sur les recherches de '
             'métier, si. Le déclenchement de ces encadrés dépend de la '
             'question posée, pas du secteur, et c’est pourquoi nous les '
             'relevons question par question plutôt que de raisonner par '
             'moyenne. La méthode est détaillée sur notre page '
             '<a href="/referencement-ia">référencement IA</a>.']},

  {'note': 'Nous joindre', 'sombre': True,
   'h2': 'Parler à un consultant',
   'tete': 'Nos locaux sont au 10 rue de Penthièvre, à Paris, et nous '
           'travaillons partout en France. Le premier échange ne coûte rien et '
           'ne vous engage à rien.',
   'corps': ['Appelez-nous au 07 43 39 25 74, ou demandez l’audit gratuit. '
             'Pour une entreprise de proximité, nous regardons d’abord les '
             'trois fiches qui occupent votre bloc local, leur nombre d’avis '
             'et leur distance, puis ce que les moteurs génératifs répondent '
             'aux questions de vos clients. Neuf minutes, devant vous, et vous '
             'repartez avec le relevé. Le détail est sur la page '
             '<a href="/audit-geo">audit GEO</a>.']}],
 'faq': [
  ('C’est quoi une agence SEO ?',
   'Une entreprise qui travaille la visibilité d’un site dans les résultats '
   'non payants des moteurs de recherche, par le contenu, la technique et la '
   'réputation. Le référencement local en est une spécialité, centrée sur la '
   'fiche d’établissement. Nous détaillons le métier général sur notre page '
   'consacrée à l’agence SEO.'),
  ('Quel est le tarif d’une agence SEO ?',
   'Il n’existe pas de prix de marché, parce qu’on achète du temps d’expert '
   'et non un livrable. Trois modes de facturation coexistent, et c’est le '
   'mode choisi plus que le montant qui détermine le résultat. Le détail est '
   'sur notre page agence SEO, et le chiffrage vient après l’audit gratuit.'),
  ('Quels sont les 3 types de SEO ?',
   'Le SEO technique, le SEO éditorial et le SEO hors site. Le référencement '
   'local emprunte aux trois, mais y ajoute un objet que les autres n’ont '
   'pas : la fiche d’établissement, qui vit en dehors du site.'),
  ('Faut-il une adresse pour apparaître dans le bloc local ?',
   'Oui. Le bloc local affiche des établissements, pas des sites, et Google '
   'vérifie l’adresse. Une entreprise sans local peut déclarer une zone '
   'desservie plutôt qu’une adresse visible, mais elle doit tout de même '
   'justifier d’une implantation réelle.'),
  ('Combien d’avis faut-il pour entrer dans le bloc local ?',
   'Il n’y a pas de seuil, et notre relevé du 30 décembre 2026 le montre : '
   'une fiche à 26 avis y figurait à côté de deux fiches à plus de cinq '
   'cents. La distance et la pertinence peuvent compenser. Les avis restent '
   'le levier le plus lent et le plus durable des trois.')],
 'voisins': voisins('audit-geo', 'agence-seo', 'agence-seo-toulouse',
                    'referencement-ia'),
 'cend': {
   'h2': 'Et dans votre bloc local, qui occupe les trois places ?',
   'p': 'Nous relevons les trois fiches affichées, leurs avis et ce que les '
        'IA répondent sur votre métier. L’audit est gratuit et sans '
        'engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'consultant-geo',
 'maj': '2026-12-22',
 'cible': {'mot': 'consultant geo', 'volume': 210, 'kd': '0',
           'notes': 'expert geo (50)'},
 'fil': 'Consultant GEO',
 'titre': 'Consultant GEO : le métier, ses livrables, quand y recourir',
 'desc': 'Un consultant GEO travaille la citabilité d’une entreprise dans les '
         'réponses des IA génératives. Ce qu’il fait, ce qu’il livre, et '
         'quand il vaut mieux qu’une agence.',
 'kick': 'Le métier',
 'h1': 'Le consultant GEO, et ce qu’il fait vraiment',
 'chapo': 'Un métier né avec les assistants génératifs. Il consiste à rendre '
          'une entreprise citable par des modèles qui rédigent des réponses '
          'au lieu d’afficher des liens.',
 'bouton': 'Parler à un consultant',
 'prio': '0.8',
 'llms': 'Consultant GEO : définition du métier, livrables concrets, '
         'différence avec un consultant SEO, et choix entre consultant et agence.',
 'service': 'Conseil GEO',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce qu’un consultant GEO ?',
    'tete': 'Un consultant GEO est un spécialiste du référencement dont le '
            'terrain est la réponse générée plutôt que la page de résultats. '
            'Il analyse ce que les modèles disent d’une entreprise, identifie '
            'les sources sur lesquelles ils s’appuient, et agit sur ces '
            'sources.',
    'corps': [
      'Le métier descend directement du conseil en référencement naturel, dont '
      'il reprend les fondamentaux : comprendre une intention de recherche, '
      'structurer une information, la rendre lisible par une machine. Ce qui '
      'change est l’arbitre. Un algorithme de classement ordonne des liens ; '
      'un modèle de langage rédige un texte et choisit qui nommer.',
      'Cette différence a une conséquence pratique. En SEO, progresser de la '
      'douzième à la septième place produit déjà un effet. En GEO, on est '
      'cité ou on ne l’est pas. Le travail vise donc un seuil, pas une '
      'progression continue.']},

   ENJEUX,

   {'note': 'Livrables',
    'h2': 'Que livre un consultant GEO ?',
    'tete': 'Des éléments vérifiables, pas des recommandations générales.',
    'pts': [
      '<b>Un relevé de citations.</b> Ce que chaque moteur répond sur un '
      'corpus de questions d’achat défini avec vous, et qui est nommé.',
      '<b>Une cartographie des sources.</b> Les pages, annuaires et '
      'publications que les modèles reprennent pour parler de votre secteur.',
      '<b>Un plan de contenu.</b> Les questions à traiter, dans quel ordre, '
      'et sous quelle forme pour être extractible par un modèle.',
      '<b>Les correctifs techniques.</b> Structure des pages, données '
      'structurées, llms.txt, accès des robots des IA, performance.',
      '<b>Un suivi daté.</b> Le même relevé, répété, pour que le progrès soit '
      'opposable et non ressenti.']},

   {'note': 'Arbitrage',
    'h2': 'Consultant ou agence : lequel choisir ?',
    'tete': 'La question n’est pas le volume de travail mais la répartition '
            'entre réflexion et exécution.',
    'corps': [
      'Un consultant seul convient quand vous disposez déjà d’une équipe '
      'capable d’exécuter : un rédacteur, un développeur, quelqu’un qui tient '
      'le site. Le consultant apporte alors le diagnostic, la méthode et le '
      'contrôle, et votre équipe produit.',
      'Une agence convient quand il faut aussi produire : écrire, publier, '
      'corriger le site, démarcher les sources tierces. Le coût est plus '
      'élevé, mais rien ne reste en attente faute de bras.',
      'NAZAR fonctionne en collectif, ce qui permet les deux configurations. '
      'L’audit gratuit sert précisément à déterminer laquelle est pertinente '
      'avant d’engager quoi que ce soit.']},
 ],
 'faq': [
   ('Quelle différence entre un consultant SEO et un consultant GEO ?',
    'Le consultant SEO travaille le positionnement dans une liste de liens. '
    'Le consultant GEO travaille la présence dans un texte rédigé par un '
    'modèle. Les compétences techniques se recoupent largement, mais le GEO '
    'ajoute l’analyse des réponses générées et le travail des sources tierces.'),
   ('Un consultant GEO peut-il garantir une citation ?',
    'Non, et il faut se méfier de qui l’affirme. Personne ne contrôle la '
    'sortie d’un modèle. Ce qu’un consultant peut faire est augmenter la '
    'probabilité d’être cité, et la mesurer dans le temps.'),
   ('Faut-il un consultant GEO si le site est déjà bien référencé ?',
    'Souvent oui. Un bon classement Google aide, mais ne suffit pas : les '
    'modèles reprennent aussi des sources tierces, et privilégient les pages '
    'qui répondent directement à une question. Un site très bien positionné '
    'peut rester absent des réponses générées.'),
   ('Combien de temps dure une mission ?',
    'Un diagnostic se livre en quelques jours. Un accompagnement se compte en '
    'mois, parce que la citabilité se construit par accumulation de signaux, '
    'et qu’un modèle réévalue ses sources progressivement.'),
 ],
 'voisins': voisins('audit-geo', 'agence-geo', 'referencement-ia', 'referencement-chatgpt'),
 'cend': {
   'h2': 'Un consultant regarde votre marché avec vous',
   'p': 'Neuf minutes de relevé en direct, gratuit et sans engagement. Vous '
        'repartez avec ce que les moteurs répondent et ce qu’il faut corriger.',
   'bouton': 'Parler à un consultant'},
},
]


PAGES += [

# --------------------------------------------------------------------------
{
 'slug': 'referencement-ia',
 'cible': {'mot': 'referencement ia', 'volume': 390, 'kd': 'n/a',
           'notes': 'seo ia (480, KD 0)'},
 'fil': 'Référencement IA',
 'titre': 'Référencement IA : la méthode et les chiffres mesurés',
 'desc': 'Référencement IA (GEO) : la définition, la méthode en trois temps, '
         'et nos relevés sur le nombre de sources que citent réellement les '
         'réponses IA. Audit gratuit en 9 minutes.',
 'kick': 'Relevés du 8 décembre 2026',
 'h1': 'Référencement IA : définition, méthode et chiffres mesurés',
 'chapo': 'Le référencement IA, aussi appelé GEO, consiste à faire citer une '
          'entreprise dans les réponses générées par ChatGPT, Google et les '
          'autres moteurs d’IA. Il se distingue du SEO sur un point précis : '
          'une réponse générative ne retient que trois à treize sources, '
          'contre dix liens sur une page de résultats. L’objectif n’est donc '
          'pas d’être bien classé, mais d’être retenu.',
 'bouton': 'Savoir si les IA vous citent',
 'prio': '0.85',
 'llms': 'Référencement IA : définition, méthode en trois temps, et relevés '
         'du nombre de sources citées par les réponses génératives.',
 'service': 'Référencement dans les IA',
 'maj': '2026-12-09',
 'blocs': [
  {'note': 'Vocabulaire',
   'h2': 'Comment s’appelle le SEO pour l’IA ?',
   'tete': 'On l’appelle GEO, pour <i>generative engine optimization</i>. Deux '
           'autres sigles circulent pour la même chose : AEO, <i>answer engine '
           'optimization</i>, et LLMO, <i>large language model optimization</i>.',
   'corps': ['Aucun des trois n’est normalisé, et la distinction entre eux tient '
             'plus au vocabulaire de chaque agence qu’à une différence de méthode. '
             'En français, « référencement IA » et « SEO IA » désignent la même '
             'pratique. Si un prestataire vous explique que GEO et AEO demandent '
             'deux budgets distincts, demandez-lui en quoi les livrables diffèrent.']},

  {'note': 'La méthode', 'sombre': True,
   'h2': 'Comment se référencer sur l’IA ?',
   'tete': 'En trois temps, et dans cet ordre. L’erreur la plus commune consiste '
           'à commencer par écrire, sans savoir ce que les IA répondent déjà sur '
           'son marché.',
   'etapes': [
     {'t': 'Mesurer d’abord', 'part': '100%', 'cle': True,
      'ici': 'La seule étape qui ne se devine pas',
      'd': 'Poser les vingt à trente questions que posent réellement vos '
           'acheteurs, relever qui est nommé dans chaque réponse, et constater '
           'où vous êtes absent. Sans ce relevé, tout le reste est une supposition.'},
     {'t': 'Écrire pour l’extraction', 'part': '68%',
      'd': 'Une réponse en première phrase, l’entreprise nommée explicitement, '
           'des faits datés et vérifiables. Un modèle reprend un passage, pas '
           'une page entière.'},
     {'t': 'Exister hors de son site', 'part': '44%',
      'd': 'Comparatifs, sélections sectorielles, interviews, vidéos. Une '
           'entreprise que seul son propre site mentionne donne peu de raisons '
           'à un modèle de la nommer.'}],
   'fin': ['Le détail du mécanisme, reformulation, récupération puis extraction, '
           'est expliqué sur notre page <a href="/referencement-chatgpt">'
           'référencement ChatGPT</a>.']},

  {'note': 'Relevé du 8 décembre 2026',
   'h2': 'Combien de sources une réponse IA cite-t-elle vraiment ?',
   'tete': 'Entre huit et treize sur les requêtes du secteur. C’est la donnée qui '
           'manque partout ailleurs, y compris dans la réponse que Google génère '
           'lui-même sur « référencement IA », laquelle ne contient aucun chiffre. '
           'Voici nos relevés, faits le 8 décembre 2026 sur Google France.',
   'tableau': {'entetes': ['Requête', 'Sources citées', 'Dont vidéo'],
               'lignes': [['agence geo', '13', '2'],
                          ['agence référencement ia', '13', '1'],
                          ['comment être cité par chatgpt', '11', '1'],
                          ['référencement chatgpt', '10', '<b>5</b>'],
                          ['référencement ia', '<b>8</b>', '2']]},
   'fin': ['Deux enseignements, l’un et l’autre vérifiables en quelques minutes. '
           'Le premier : le nombre de places est petit et il varie du simple au '
           'double selon la requête. Viser une question où la réponse ne retient '
           'que huit sources est structurellement plus accessible que viser celle '
           'qui en retient treize.',
           'Le second est plus inattendu. <b>Sur les cinq requêtes relevées, '
           'YouTube est cité dans les cinq</b>, et jusqu’à la moitié des sources '
           'sur « référencement chatgpt ». La vidéo n’est pas un canal annexe du '
           'référencement IA : c’est une source que les moteurs lisent et '
           'attribuent au même titre qu’une page. Une entreprise qui ne publie '
           'que des articles se prive d’une part importante des emplacements '
           'disponibles.']},

  {'note': 'Priorités', 'sombre': True,
   'h2': 'Quelles IA comptent vraiment en France ?',
   'tete': 'ChatGPT, très largement, et loin devant les autres. Nous le mesurons '
           'sur nos propres données de recherche : sur onze mois, les requêtes '
           'contenant « chatgpt » représentent 396 impressions. Celles contenant '
           '« perplexity », « gemini », « mistral » ou « copilot » : zéro.',
   'corps': ['Cette asymétrie a une conséquence pratique. Publier dix pages, une '
             'par moteur, répartit l’effort sur neuf cibles sans demande '
             'mesurable, et dilue un domaine jeune au lieu de le renforcer. Mieux '
             'vaut une page excellente sur le moteur qui concentre la demande, '
             'mesurée pendant trois semaines, puis répliquée si le format tient.',
             'La réserve à garder en tête, car elle joue dans l’autre sens : une '
             'page sans volume de recherche Google peut malgré tout être citée '
             'par l’IA concernée. C’est précisément la thèse du métier. Mais on '
             'le vérifie sur la cible qui porte la demande avant de le parier '
             'sur les autres.']},

  {'note': 'Comparaison',
   'h2': 'Référencement IA et SEO classique : ce qui change',
   'tete': 'Les bases techniques restent communes. Ce qui change est le nombre '
           'de places, la nature du signal, et la façon dont la visite arrive.',
   'tableau': {'entetes': ['', 'SEO classique', 'Référencement IA'],
               'lignes': [
                 ['Places disponibles', 'Dix liens, plus les suivantes',
                  'Huit à treize sources, sans page deux'],
                 ['Unité retenue', 'La page', 'Un passage de quelques phrases'],
                 ['Signal dominant', 'Les liens entrants',
                  'Les mentions de marque chez des tiers'],
                 ['Forme des requêtes', 'Deux ou trois mots',
                  'Des questions entières, orientées décision'],
                 ['Nature de la visite', 'Comparaison après le clic',
                  'Comparaison avant le clic, visiteur déjà convaincu']]},
   'fin': ['La dernière ligne explique l’intérêt économique de l’exercice. Un '
           'visiteur qui arrive depuis une réponse générative a vu son choix '
           'arbitré en amont. Le volume est plus faible qu’en SEO, le taux de '
           'transformation nettement plus élevé.']},

  {'note': 'Fausses pistes', 'sombre': True,
   'h2': 'Ce qui ne marche pas',
   'tete': 'Trois pratiques circulent largement. Aucune ne résiste à la '
           'vérification.',
   'pts': ['<b>Les instructions cachées à destination du modèle.</b> Du texte '
           'invisible demandant d’être recommandé. C’est détectable, sans effet, '
           'et assimilé à de la manipulation par les moteurs.',
           '<b>L’achat d’une place dans un comparatif.</b> Un classement payant '
           'que personne ne consulte n’est pas une source que les modèles '
           'reprennent. Ce qui compte est la fréquence et la cohérence des '
           'mentions, pas leur acquisition.',
           '<b>La publication en volume.</b> Vingt pages génériques pèsent moins '
           'qu’une seule qui répond réellement à une question mal traitée '
           'ailleurs.']},

  {'note': 'Point de départ',
   'h2': 'Comment savoir où vous en êtes',
   'tete': 'En posant les questions de vos acheteurs et en relevant les réponses. '
           'Une mesure isolée ne dit rien, car ces réponses varient d’une semaine '
           'à l’autre. Un relevé utile tient en trois colonnes : la question, les '
           'entreprises nommées, votre présence ou votre absence.',
   'corps': ['C’est l’objet de l’<a href="/audit-geo">audit GEO</a> de NAZAR. Nous '
             'posons vos questions devant vous, en direct, et vous repartez avec '
             'le relevé, que vous travailliez ensuite avec nous ou non. Neuf '
             'minutes suffisent.']}],
 'faq': [
  ('Comment se référencer sur l’IA ?',
   'En trois temps : relever ce que les IA répondent déjà sur votre marché, '
   'réécrire vos pages pour qu’un passage soit extractible, puis développer les '
   'mentions de votre marque chez des tiers. Il n’existe ni inscription ni fiche '
   'à remplir : les moteurs lisent le web ouvert.'),
  ('Comment s’appelle le SEO pour l’IA ?',
   'GEO, pour generative engine optimization. On rencontre aussi AEO et LLMO, qui '
   'désignent la même pratique. En français, « référencement IA » et « SEO IA » '
   'sont équivalents.'),
  ('Quelles sont les IA les plus utilisées ?',
   'ChatGPT domine très largement en France, devant Gemini, intégré aux Aperçus '
   'IA de Google, et Perplexity. Sur nos propres données de recherche, les '
   'requêtes mentionnant ChatGPT représentent 396 impressions sur onze mois, '
   'contre zéro pour les autres moteurs cités nommément.'),
  ('Le référencement IA remplace-t-il le SEO ?',
   'Non. Les bases techniques du SEO, indexation propre, structure claire, pages '
   'lisibles, restent la condition d’entrée : une page qu’un robot ne peut pas '
   'lire ne sera jamais citée. Le référencement IA s’ajoute au SEO, il ne s’y '
   'substitue pas.'),
  ('Combien de temps avant d’être cité ?',
   'Sur la recherche en direct, une page republiée et réindexée peut être reprise '
   'en quelques jours. Sur la mémoire interne d’un modèle, l’échelle est celle '
   'd’une version, donc plusieurs mois. Le travail commence donc par les '
   'questions qui déclenchent une recherche web.')],
 'voisins': voisins('audit-geo', 'referencement-chatgpt', 'agence-geo', 'consultant-geo'),
 'cend': {
   'h2': 'Les IA citent-elles votre entreprise ?',
   'p': 'Nous posons la question devant vous, en direct, et vous repartez avec '
        'le relevé. Gratuit, sans engagement.',
   'bouton': 'Savoir si les IA me citent'},
},

# --------------------------------------------------------------------------
{
 'slug': 'referencement-chatgpt',
 'cible': {'mot': 'referencement chatgpt', 'volume': 320, 'kd': 'n/a',
           'notes': 'comment etre cite par chatgpt'},
 'fil': 'Référencement ChatGPT',
 'titre': 'Référencement ChatGPT : comment être cité dans ses réponses',
 'desc': 'Comment être référencé et cité par ChatGPT : le mécanisme, les cinq '
         'leviers qui marchent, ce qui ne sert à rien, et qui est cité à votre '
         'place. Audit GEO gratuit en 9 minutes.',
 'kick': 'Le moteur le plus consulté par vos acheteurs',
 'h1': 'Référencement ChatGPT : comment être cité dans ses réponses',
 'chapo': 'Pour être cité par ChatGPT, une page doit répondre à la question dès '
          'sa première phrase, nommer l’entreprise explicitement plutôt que dire '
          '« nous », avancer des faits datés et vérifiables, être relayée '
          'ailleurs que sur son propre site, et laisser le robot OAI-SearchBot '
          'la lire. Aucune inscription, aucune fiche et aucun achat ne donnent '
          'accès aux citations : elles se gagnent sur le contenu.',
 'bouton': 'Savoir ce que ChatGPT dit de moi',
 'prio': '0.85',
 'llms': 'Référencement ChatGPT : le mécanisme de sélection des sources, les '
         'cinq leviers qui agissent, et ce qui ne sert à rien.',
 'service': 'Référencement dans ChatGPT',
 'maj': '2026-12-09',
 'blocs': [
  {'note': 'Le mécanisme',
   'h2': 'Comment être référencé sur ChatGPT ?',
   'tete': 'ChatGPT puise à deux endroits distincts : la mémoire formée pendant '
           'son entraînement, figée jusqu’à la version suivante, et une recherche '
           'web lancée au moment de la question, qui lit quelques pages et les '
           'cite avec un lien. Le référencement ne joue que sur le second.',
   'corps': ['La distinction est pratique, et elle décide de ce sur quoi vous '
             'pouvez agir. Sur la mémoire d’entraînement, rien n’est jouable à '
             'court terme : elle favorise les marques déjà massivement présentes '
             'sur le web au moment de la collecte. Sur la recherche en direct, '
             'tout l’est, et c’est elle qui se déclenche sur les questions '
             'd’achat, récentes ou localisées.',
             'Quand une réponse affiche des liens, vous êtes dans ce second cas. '
             'L’objectif devient alors précis : figurer parmi les quelques pages '
             'que le modèle va lire avant de rédiger sa réponse. Pas être bien '
             'classé dans une liste de dix résultats, mais faire partie des '
             'trois ou quatre sources retenues.'],
   'etapes': [
     {'t': 'La question est reformulée', 'part': '100%',
      'd': 'Le modèle transforme la demande en plusieurs requêtes, souvent plus '
           'précises que ce que la personne a tapé.'},
     {'t': 'Quelques pages sont récupérées', 'part': '42%',
      'd': 'Un nombre réduit de résultats, bien inférieur aux dix liens d’une '
           'page de recherche. Une page que le robot ne peut pas lire ne passe '
           'pas cette étape.'},
     {'t': 'Un passage est extrait, pas une page', 'part': '14%', 'cle': True,
      'ici': 'C’est ici que tout se joue',
      'd': 'Le modèle reprend quelques phrases et les attribue. C’est ce passage '
           'qui décide de votre citation, pas la qualité moyenne de la page.'}]},

  {'note': 'Ce qui marche', 'sombre': True,
   'h2': 'Comment être cité par ChatGPT ?',
   'tete': 'Cinq leviers, et aucun n’est un secret technique. Ce sont les '
           'qualités d’un contenu de référence, poussées plus loin que ne le '
           'fait un contenu commercial ordinaire.',
   'pts': ['<b>Répondre dès la première phrase.</b> Le modèle extrait un passage, '
           'pas une page. Une introduction qui retarde la réponse fait perdre '
           'l’extrait au profit d’un concurrent plus direct.',
           '<b>Se nommer explicitement.</b> Écrire « NAZAR, agence GEO française » '
           'plutôt que « nous ». Un modèle associe des entités nommées ; il ne '
           'devine pas qui est « nous » dans un paragraphe isolé de son contexte.',
           '<b>Donner des faits datés et vérifiables.</b> Un chiffre sourcé, une '
           'date de mise à jour réelle, une méthode décrite. C’est ce qui sépare '
           'une page citable d’une page promotionnelle.',
           '<b>Exister ailleurs que sur son site.</b> Annuaires, comparatifs, '
           'interviews, contributions, vidéos. Une entreprise que seul son propre '
           'site mentionne donne peu de raisons à un modèle de la nommer.',
           '<b>Laisser les robots lire.</b> OAI-SearchBot et ChatGPT-User doivent '
           'pouvoir accéder au site. Un blocage dans le fichier robots.txt est un '
           'retrait volontaire du jeu, et il passe souvent inaperçu pendant des '
           'mois.']},

  {'note': 'Une nuance qui compte',
   'h2': 'Comment être mentionné dans ChatGPT ?',
   'tete': 'En étant nommé par une source que le modèle a lue, ou par sa mémoire '
           'd’entraînement. D’où une distinction qui compte : être mentionné, '
           'c’est voir son nom écrit dans une réponse. Être cité, c’est voir son '
           'nom accompagné d’un lien vers son site. Les deux ont de la valeur, '
           'mais pas la même.',
   'corps': ['Une mention sans lien vient le plus souvent de la mémoire du '
             'modèle, ou d’une source tierce qui parle de vous sans que vous '
             'soyez la source lue. Elle construit la préférence de marque et '
             'prépare une recherche ultérieure, mais elle n’amène aucun visiteur.',
             'Une citation avec lien vient d’une page que le modèle a lue à '
             'l’instant. Elle amène un visiteur déjà convaincu, puisque la '
             'comparaison a eu lieu avant son arrivée. C’est l’objectif '
             'opérationnel du <a href="/referencement-ia">référencement IA</a>, '
             'et c’est celui qui se mesure.']},

  {'note': 'SearchGPT', 'sombre': True,
   'h2': 'Comment être référencé et cité sur SearchGPT ?',
   'tete': 'SearchGPT n’est pas un moteur séparé mais la fonction de recherche '
           'web intégrée à ChatGPT. Le travail est donc le même, à une exigence '
           'près : la fraîcheur compte davantage, parce que ces réponses '
           's’appuient sur des pages lues à la seconde.',
   'corps': ['Concrètement, une page mise à jour avec une date visible et des '
             'données de l’année en cours est reprise plus volontiers qu’une page '
             'intemporelle. Sur un marché qui bouge, republier une page tous les '
             'trimestres avec les chiffres actualisés pèse plus lourd que d’en '
             'publier trois nouvelles.']},

  {'note': 'Relevé du 8 décembre 2026',
   'h2': 'Qui est cité aujourd’hui, à votre place ?',
   'tete': 'La question se vérifie plutôt qu’elle ne se suppose. Voici ce que la '
           'réponse générative de Google affiche sur les deux requêtes '
           'principales de ce sujet, relevé le 8 décembre 2026.',
   'tableau': {'entetes': ['Requête', 'Sources citées par la réponse IA'],
               'lignes': [
                 ['référencement chatgpt',
                  'Dix sources, dont trois agences françaises et <b>cinq vidéos YouTube</b>'],
                 ['comment être cité par chatgpt',
                  'Onze sources, dont six agences ou éditeurs d’outils, et une vidéo']]},
   'fin': ['Un enseignement saute aux yeux : sur la première requête, la moitié '
           'des sources retenues sont des vidéos. La vidéo n’est pas un canal '
           'annexe du référencement IA, c’est une source que les moteurs '
           'génératifs lisent et attribuent au même titre qu’une page. Une '
           'entreprise qui ne publie que des articles se prive de la moitié des '
           'emplacements disponibles.',
           'Le second enseignement est plus brutal : ces listes changent tous les '
           'mois, et une entreprise absente ne reçoit aucune alerte. Chaque '
           'question posée sans que vous soyez nommé est une question où un '
           'concurrent l’est à votre place.']},

  {'note': 'Fausses pistes', 'sombre': True,
   'h2': 'Ce qui ne sert à rien',
   'tete': 'Trois pratiques circulent dans les conférences et les carrousels. '
           'Aucune ne tient à l’épreuve.',
   'pts': ['<b>Écrire des instructions cachées à destination du modèle.</b> Du '
           'texte invisible demandant d’être recommandé. C’est détectable, '
           'inefficace, et assimilé à de la manipulation par les moteurs.',
           '<b>Acheter une place dans un comparatif.</b> Un classement payant que '
           'personne ne lit n’est pas une source que les modèles reprennent. Ce '
           'qui compte est la fréquence et la cohérence des mentions, pas leur '
           'achat.',
           '<b>Publier en volume.</b> Vingt pages génériques apportent moins '
           'qu’une seule page qui répond réellement à une question que personne '
           'n’a traitée correctement.']},

  {'note': 'Mesurer',
   'h2': 'Comment savoir si ma marque est mentionnée par ChatGPT ?',
   'tete': 'En posant les questions que posent vos acheteurs, en relevant les '
           'réponses, et en recommençant régulièrement. Une mesure ponctuelle ne '
           'dit rien : ces réponses varient d’une semaine à l’autre.',
   'corps': ['Le relevé utile tient en trois colonnes : la question posée, les '
             'entreprises nommées dans la réponse, et la présence ou l’absence de '
             'la vôtre. Répété sur une vingtaine de questions représentatives de '
             'votre marché, il donne une photographie exploitable en une heure.',
             'C’est exactement l’objet de l’<a href="/audit-geo">audit GEO</a> de '
             'NAZAR : nous posons vos questions devant vous, en direct, et vous '
             'repartez avec le relevé. Neuf minutes suffisent à voir où vous en '
             'êtes.']}],
 'faq': [
  ('Comment se faire référencer par ChatGPT ?',
   'Il n’existe aucune inscription ni fiche à remplir. ChatGPT lit le web ouvert '
   'au moment de la question. Se faire référencer consiste donc à publier des '
   'pages lisibles par ses robots, qui répondent directement à une question, et à '
   'être relayé ailleurs que sur son propre site.'),
  ('Comment s’appelle le référencement sur les IA ?',
   'On l’appelle GEO, pour generative engine optimization, parfois AEO pour '
   'answer engine optimization. Les deux désignent la même chose : le travail qui '
   'fait qu’un moteur génératif nomme votre entreprise dans sa réponse plutôt que '
   'celle d’un concurrent.'),
  ('Peut-on payer pour apparaître dans les réponses de ChatGPT ?',
   'La publicité dans ChatGPT existe désormais, mais elle est distincte des '
   'citations organiques : une annonce est identifiée comme telle. Être nommé '
   'dans le corps d’une réponse ne s’achète pas, cela se travaille.'),
  ('Mon site est bien placé sur Google, suis-je cité par ChatGPT ?',
   'Pas automatiquement. Les deux systèmes se recoupent sans se confondre. Un '
   'site très bien positionné peut rester absent des réponses générées s’il ne '
   'répond pas directement aux questions posées, ou si les sources tierces '
   'parlent surtout de ses concurrents.'),
  ('Combien de temps avant d’être cité ?',
   'Sur la recherche en direct, une page republiée et réindexée peut être reprise '
   'en quelques jours. Sur la mémoire du modèle, l’échelle est celle d’une '
   'version, donc plusieurs mois. C’est pourquoi le travail commence par les '
   'questions qui déclenchent une recherche web.')],
 'voisins': voisins('audit-geo', 'agence-geo', 'consultant-geo', 'referencement-ia'),
 'cend': {
   'h2': 'Que répond ChatGPT quand on cherche votre métier ?',
   'p': 'Nous posons la question devant vous, en direct, et vous repartez avec '
        'le relevé. Gratuit, sans engagement.',
   'bouton': 'Savoir ce que ChatGPT dit de moi'},
},
]


# --------------------------------------------------------------------------
# Blog
# --------------------------------------------------------------------------
# Les articles portent 'parent': 'blog', une date et un resume. Ils se
# declarent en Article, pas en Service. C'est eux qui travaillent la
# citation : les moteurs generatifs reprennent des pages qui repondent a
# une question, pas des pages d'offre.

JOUR = '2026-11-16'

PAGES += [

# --------------------------------------------------------------------------
{
 'slug': 'blog',
 'maj': '2026-12-22',
 'cible': {'mot': None, 'volume': 0, 'kd': 'n/a',
           'notes': "page d'index : navigation, aucune cible"},
 'fil': 'Blog',
 'titre': 'Blog : comprendre le référencement dans les IA | NAZAR',
 'desc': 'Articles de fond sur le GEO et le référencement dans les IA '
         'génératives : définitions, méthode, formats que les modèles '
         'citent et vocabulaire du marché.',
 'kick': 'Ressources',
 'h1': 'Comprendre le référencement dans les IA',
 'chapo': 'Des articles de fond, écrits pour répondre à une question précise. '
          'C’est la forme que les moteurs génératifs reprennent, et c’est '
          'aussi la plus utile à lire.',
 'bouton': 'Demander un audit gratuit',
 'prio': '0.7',
 'llms': 'Blog NAZAR : articles de fond sur le GEO, le référencement IA, '
         'llms.txt et le vocabulaire du marché.',
 'blocs': [],
 'liste': True,
 'voisins': voisins('audit-geo', 'agence-geo', 'referencement-ia'),
 'cend': {
   'h2': 'Et sur votre marché, que répondent les IA ?',
   'p': 'L’audit GEO est gratuit, en direct, sans engagement. Neuf minutes '
        'de relevé avec un consultant.',
   'bouton': 'Demander un audit gratuit'},
},

# --------------------------------------------------------------------------
{
 'slug': 'ai-mode',
 'cible': {'mot': 'ai mode', 'volume': 22200, 'kd': 17,
           'notes': 'mode ia google, ia mode. Intention mixte : beaucoup '
                    'cherchent a UTILISER la fonctionnalite, pas a se '
                    'referencer. Page de notoriete, pas d acquisition.'},
 'parent': 'blog', 'date': '2026-12-21',
 'fil': 'AI Mode',
 'titre': 'AI Mode de Google : comment y être cité | NAZAR',
 'desc': 'AI Mode, le mode IA de Google, est en France depuis juillet 2026. '
         'Comment il fabrique ses réponses, et comment devenir une source '
         'qu’il cite.',
 'kick': 'Article',
 'h1': 'AI Mode : le mode IA de Google, et ce qu’il change pour votre visibilité',
 'resume': 'Le mode IA de Google répond par un texte rédigé au lieu d’une liste '
           'de liens. Comment il choisit ses sources, et ce qu’il faut faire '
           'pour en être une.',
 'chapo': 'AI Mode est l’onglet de Google qui répond à votre question par un '
          'texte rédigé, au lieu d’afficher une liste de liens. Il est '
          'disponible en France depuis le 22 juillet 2026, gratuitement, dans '
          'le navigateur et dans l’application Google. Pour une entreprise, il '
          'déplace la question : il ne s’agit plus seulement d’être classé, il '
          's’agit d’être cité.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.8',
 'llms': 'AI Mode, le mode IA de Google : fonctionnement par query fan-out, '
         'consequences pour les entreprises, et methode pour devenir une '
         'source citee.',
 'blocs': [
   {'note': 'L’essentiel',
    'h2': 'AI Mode : l’essentiel en une minute',
    'tete': 'AI Mode est un mode de recherche à part entière, accessible depuis '
            'un onglet « Mode IA » à côté de « Tous », « Images » et '
            '« Actualités ». Vous posez une question en langage naturel, et '
            'Google renvoie une réponse rédigée accompagnée de quelques liens '
            'sources.',
    'pts': ['<b>Ce n’est pas l’aperçu IA.</b> L’aperçu IA est l’encadré qui '
            's’affiche en haut des résultats classiques. AI Mode est un onglet '
            'distinct, où il n’y a plus de résultats classiques du tout.',
            '<b>C’est gratuit et c’est dans Google.</b> Pas d’abonnement, pas '
            'd’application à installer. Les modèles les plus récents sont en '
            'revanche réservés aux abonnés Google AI.',
            '<b>La France a attendu.</b> La fonctionnalité existait aux '
            'États-Unis depuis mai 2025. Son arrivée en France, le 22 juillet '
            '2026, a été retardée par des obstacles réglementaires.'],
    'tableau': {'entetes': ['', 'Aperçu IA', 'Mode IA'],
                'lignes': [
                  ['Où', 'En haut des résultats classiques', 'Un onglet séparé'],
                  ['Résultats classiques', 'Toujours présents en dessous',
                   'Absents'],
                  ['Forme de la question', 'Une recherche ordinaire',
                   'Une question en langage naturel, souvent longue'],
                  ['Conversation', 'Non', 'Oui, on peut relancer']]},
    'fin': ['La confusion entre les deux est la plus répandue, et elle a une '
            'conséquence pratique : une entreprise citée dans l’aperçu IA n’est '
            'pas forcément citée dans le Mode IA, et inversement. Ce sont deux '
            'emplacements à vérifier séparément.']},

   {'note': 'Mécanisme', 'sombre': True,
    'h2': 'Comment ça fonctionne, étape par étape',
    'tete': 'Google décompose votre question avant d’y répondre. Ce mécanisme '
            'porte un nom, et Google le documente lui-même : le <i>query '
            'fan-out</i>, l’éclatement de la requête en plusieurs recherches '
            'lancées en parallèle.',
    'etapes': [
      {'t': 'Vous posez une question', 'part': '100%',
       'd': 'En langage naturel, souvent plus longue qu’une recherche '
            'ordinaire. Par exemple : quelle agence choisir pour être visible '
            'sur ChatGPT.'},
      {'t': 'Google la découpe en sous-questions', 'part': '72%',
       'd': 'Pas une recherche, mais plusieurs, lancées en même temps sur des '
            'angles différents. L’exemple donné par Google : pour « comment '
            'réparer une pelouse envahie de mauvaises herbes », il lance aussi '
            '« meilleurs herbicides » et « désherber sans produits chimiques ».'},
      {'t': 'Il récupère des pages pour chacune', 'part': '40%',
       'd': 'Dans son index habituel. Une page non indexée, ou inéligible à '
            'l’affichage d’un extrait, ne peut pas entrer ici. C’est la '
            'condition que Google énonce explicitement.'},
      {'t': 'Il rédige une réponse unique', 'part': '15%', 'cle': True,
       'ici': 'Quelques sources seulement sont citées',
       'd': 'À partir de ces pages, puis il en cite une poignée. C’est à cette '
            'étape que se joue votre présence, et elle ne dépend pas seulement '
            'de votre position sur la requête de départ.'}],
    'fin': ['Google documente l’existence du fan-out dans son '
            '<a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" '
            'rel="nofollow">guide d’optimisation pour les fonctionnalités d’IA '
            'générative</a>, mais ne publie ni les sous-requêtes exécutées, ni '
            'les critères de sélection des sources. Tout ce qui circule au-delà '
            'relève de l’observation, pas de la documentation.',
            'Le même guide contient un avertissement que peu de monde relaie : '
            '<b>créer une page distincte pour chaque variation de sous-requête, '
            'dans le but de peser sur les réponses, relève de la politique '
            'anti-spam sur le contenu produit à grande échelle.</b> La bonne '
            'réponse n’est donc pas de multiplier les pages, mais de couvrir '
            'les sous-questions à l’intérieur de celles qui existent.']},

   {'note': 'Conséquences', 'sombre': True,
    'h2': 'Ce que ça change pour une entreprise',
    'tete': 'Trois conséquences concrètes, dans l’ordre où elles vous '
            'atteindront. Elles tiennent toutes à la même cause : une réponse '
            'rédigée n’a de la place que pour quelques sources, là où une page '
            'de résultats en affichait dix.',
    'pts': ['<b>Le trafic de haut de tunnel se tarit.</b> Les questions de '
            'définition trouvent leur réponse dans le Mode IA sans clic. Les '
            'pages qui vivaient de ces questions perdront des visiteurs, même '
            'en restant bien classées.',
            '<b>La citation devient l’actif.</b> Être la quatrième source citée '
            'n’a pas la même valeur qu’être la quatorzième d’une page de '
            'résultats : au-delà de la poignée retenue, vous n’existez pas.',
            '<b>Un concurrent peut être cité à votre place sur votre propre '
            'marché.</b> C’est le cas que nous voyons le plus souvent en audit : '
            'une question d’achat renvoie une réponse qui nomme trois '
            'concurrents et pas vous, alors que vous êtes bien classé sur '
            'Google. Les deux mécanismes sont distincts.'],
    'fin': ['L’ampleur se mesure. Sur les 364 pages de résultats que nous avons '
            'relevées les 18 et 19 décembre 2026 pour construire notre plan '
            'éditorial, 357 affichaient déjà une réponse générée par Google. '
            'Autrement dit, la question n’est plus de savoir si votre marché '
            'est concerné.',
            'Ce qu’il faut en faire : couvrir explicitement les sous-questions '
            'probables de votre marché, écrire des passages qui se tiennent '
            'seuls, et exister ailleurs que sur votre site, car Google compose '
            'aussi à partir d’annuaires, d’avis et de pages tierces. C’est le '
            'travail que nous appelons le GEO, et que nous '
            '<a href="/blog/geo-vs-seo">distinguons du SEO classique</a>.']},

   {'note': 'Accès',
    'h2': 'Comment activer le Mode IA ?',
    'tete': 'Il n’y a rien à activer. Sur une recherche Google, l’onglet '
            '« Mode IA » apparaît dans la barre d’outils, à côté de « Tous » et '
            '« Images ». Vous pouvez aussi aller directement sur google.com/ai, '
            'ou utiliser l’application Google sur Android et iOS.',
    'ol': ['Lancez une recherche sur Google, depuis un navigateur ou '
           'l’application.',
           'Repérez l’onglet « Mode IA » dans la barre d’outils, au-dessus des '
           'résultats.',
           'Posez votre question en entier, comme vous la diriez à quelqu’un.'],
    'fin': ['Si l’onglet ne s’affiche pas : vérifiez que vous êtes connecté à un '
            'compte Google, que la langue de l’interface est bien le français, '
            'et que vous n’êtes pas en navigation privée. Le déploiement s’est '
            'fait par vagues, et certains comptes l’ont reçu plus tard que '
            'd’autres. Google détaille les conditions d’accès dans son '
            '<a href="https://support.google.com/websearch/answer/16011537" '
            'rel="nofollow">aide officielle</a>.']},

   {'note': 'Définition',
    'h2': 'C’est quoi AI Mode ?',
    'tete': 'AI Mode est le nom anglais du Mode IA de Google : un mode de '
            'recherche qui répond par un texte rédigé plutôt que par une liste '
            'de liens. Il s’appuie sur les modèles Gemini et sur l’index de '
            'Google.',
    'corps': ['La différence avec un assistant comme ChatGPT tient en un point : '
              'AI Mode est adossé à l’index de recherche de Google et cite ses '
              'sources sous la réponse. Ce n’est pas une conversation libre, '
              'c’est une recherche reformulée. La conséquence est directe pour '
              'une entreprise : ce qui vous rend citable dans l’un ne vous rend '
              'pas automatiquement citable dans l’autre. Nous détaillons ce '
              'mécanisme de sélection sur <a href="/referencement-ia">cette '
              'page</a>.']},

   {'note': 'Homonymie',
    'h2': 'Qu’est-ce que l’IA mode ?',
    'tete': 'C’est la même chose, écrite dans l’autre sens, et c’est une requête '
            'que beaucoup de gens tapent en cherchant le Mode IA de Google.',
    'corps': ['Attention toutefois à une homonymie qui fausse les recherches : '
              '« IA mode » désigne aussi, dans un tout autre contexte, '
              'l’intelligence artificielle appliquée à l’industrie de la mode et '
              'du vêtement. Si vous cherchez des outils de création de vêtements '
              'par IA, ce n’est pas de cela qu’il est question ici.']},

   {'note': 'À faire',
    'h2': 'Ce que nous recommandons de faire dès maintenant',
    'tete': 'Quatre gestes, dans cet ordre, et sans aucun outil payant. Le '
            'premier compte plus que les trois autres : tant que vous n’avez pas '
            'relevé ce que le Mode IA répond sur votre marché, tout le reste est '
            'une supposition.',
    'ol': ['Posez au Mode IA les cinq questions que posent vos prospects. Notez '
           'qui est cité. Datez la capture.',
           'Vérifiez que vos pages répondent en tête de section, et non après '
           'trois paragraphes d’introduction.',
           'Ajoutez un fichier <a href="/blog/llms-txt">llms.txt</a> à la racine '
           'de votre site.',
           'Refaites le relevé un mois plus tard. C’est la seule mesure qui '
           'vaille : la position dans les réponses, pas le trafic.'],
    'fin': ['Si vous préférez que ce relevé soit fait devant vous, c’est l’objet '
            'de notre <a href="/audit-geo">audit GEO</a>, et il est gratuit.']}],
 'faq': [
   ('Le Mode IA remplace-t-il les résultats de recherche classiques ?',
    'Non. Le Mode IA est un onglet distinct, à côté de « Tous » et « Images ». '
    'Les résultats classiques restent accessibles et continuent de fonctionner. '
    'Ce qui change est la part des recherches qui trouvent leur réponse sans '
    'passer par eux.'),
   ('Y a-t-il de la publicité dans le Mode IA en France ?',
    'Aucune publicité n’était prévue dans ce format en France au moment du '
    'lancement, en juillet 2026. C’est une décision qui peut évoluer, et elle '
    'diffère déjà de ce qui se pratique aux États-Unis.'),
   ('Comment savoir si mon entreprise est citée dans le Mode IA ?',
    'En posant vous-même les questions de vos acheteurs dans l’onglet Mode IA, '
    'et en relevant les noms cités sous la réponse. Une mesure isolée ne dit '
    'rien : ces réponses varient d’une semaine à l’autre, il faut donc répéter '
    'le relevé.'),
   ('Faut-il créer une page par sous-question du fan-out ?',
    'Non, et Google l’écrit explicitement dans son guide : créer une page par '
    'variation pour peser sur les réponses relève de sa politique anti-spam sur '
    'le contenu produit à grande échelle. Les sous-questions se couvrent à '
    'l’intérieur des pages existantes.')],
 'voisins': voisins('audit-geo', 'referencement-ia', 'geo-vs-seo', 'agence-geo'),
 'cend': {
   'h2': 'Que répond le Mode IA quand on cherche votre métier ?',
   'p': 'Nous posons la question devant vous, en direct, et vous repartez avec '
        'le relevé. L’audit GEO est gratuit et sans engagement. Neuf minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'ai-overview',
 'cible': {'mot': 'ai overview', 'volume': 3600, 'kd': 16,
           'notes': 'apercu ia google. Intention mixte : beaucoup cherchent a '
                    'DESACTIVER la fonctionnalite. Page de notoriete.'},
 'parent': 'blog', 'date': '2026-12-24',
 'fil': 'Aperçu IA',
 'titre': 'Aperçu IA Google : y être cité, ou s’en exclure | NAZAR',
 'desc': 'L’Aperçu IA ne se désactive pas côté utilisateur. Mais un '
         'propriétaire de site peut s’en exclure sans le savoir. Comment y '
         'être cité à la place.',
 'kick': 'Article',
 'h1': 'Aperçu IA de Google : comment y être cité, et comment on s’en exclut sans le vouloir',
 'resume': 'L’encadré généré au-dessus des résultats. Ce qu’il est, pourquoi '
           'on ne peut pas l’éteindre, et le réglage Search Console qui peut '
           'vous en sortir à votre insu.',
 'chapo': 'L’Aperçu IA est l’encadré rédigé que Google affiche au-dessus des '
          'résultats classiques, en France depuis le 22 juillet 2026. Un '
          'internaute ne peut pas le désactiver : la page d’aide de Google le '
          'dit. Un propriétaire de site, lui, peut s’en exclure, et c’est '
          'précisément le réglage que personne ne pense à vérifier.',
 'bouton': 'Demander un audit GEO gratuit',
 'prio': '0.8',
 'llms': 'Apercu IA de Google : definition, impossibilite de le desactiver '
         'cote utilisateur, controle Search Console pour les proprietaires de '
         'site, et methode pour devenir une source citee.',
 'blocs': [
   {'note': 'L’essentiel',
    'h2': 'Aperçu IA : l’essentiel en une minute',
    'tete': 'C’est une réponse rédigée par Google, affichée au-dessus des '
            'résultats classiques, avec quelques liens sources sur le côté. '
            'Les résultats habituels restent dessous : l’Aperçu IA ne les '
            'remplace pas, il les repousse vers le bas.',
    'pts': ['<b>Ce n’est pas le Mode IA.</b> Le Mode IA est un onglet séparé, '
            'où il n’y a plus de résultats classiques du tout. Nous '
            'détaillons la différence sur notre page '
            '<a href="/blog/ai-mode">AI Mode</a>.',
            '<b>Il ne se déclenche pas partout.</b> Sur les requêtes de '
            'marque ou de navigation, Google s’en passe souvent. Sur les '
            'questions, presque toujours.',
            '<b>Il change la valeur d’une position.</b> Être premier sous un '
            'encadré qui répond déjà ne vaut pas être premier sans encadré. '
            'La citation devient l’enjeu, pas seulement le rang.']},

   {'note': 'Activation',
    'h2': 'Comment activer l’Aperçu IA ?',
    'tete': 'Il n’y a rien à activer. L’Aperçu IA s’affiche de lui-même sur '
            'les requêtes où Google juge utile de le faire, pour tout le '
            'monde, sans réglage ni inscription.',
    'corps': ['S’il ne s’affiche pas chez vous, trois causes habituelles : la '
              'requête ne le déclenche pas, vous naviguez hors connexion à un '
              'compte Google, ou vous utilisez l’onglet « Web », qui sert '
              'justement à les éviter. Rien de tout cela n’est un réglage que '
              'vous auriez à corriger.']},

   {'note': 'Désactivation',
    'h2': 'Comment désactiver Aperçu généré par l’IA ?',
    'tete': 'Vous ne pouvez pas, et c’est Google qui l’écrit dans sa propre '
            'page d’aide. Il n’existe aucun interrupteur, ni dans les '
            'paramètres du compte, ni dans le navigateur.',
    'corps': ['Le contournement le plus répandu est l’onglet « Web », qui '
              'affiche les résultats classiques seuls. Il fonctionne, mais ce '
              'n’est pas une option documentée comme telle : Google peut la '
              'faire évoluer sans préavis. Les extensions de navigateur qui '
              'promettent de supprimer ces encadrés relèvent du même registre.',
              'C’est la question la plus posée par les internautes français '
              'sur ce sujet, et elle dit quelque chose d’utile à une '
              'entreprise : vos acheteurs subissent cet encadré autant qu’ils '
              'le consultent. Y être cité n’est pas une faveur, c’est la '
              'seule façon d’exister dans un espace qu’ils ne peuvent pas '
              'fermer.']},

   {'note': 'France',
    'h2': 'L’Aperçu IA est-il disponible en France ?',
    'tete': 'Oui, depuis le 22 juillet 2026, en même temps que le Mode IA. '
            'La fonctionnalité existait aux États-Unis depuis 2024 ; son '
            'arrivée en France a été retardée par des obstacles '
            'réglementaires.',
    'corps': ['Elle est active par défaut pour tout le monde, sans '
              'inscription. Nos propres relevés montrent qu’elle se déclenche '
              'sur la quasi-totalité des requêtes commerciales de notre '
              'secteur : sur les 364 pages de résultats que nous avons '
              'relevées les 18 et 19 décembre 2026, 357 en affichaient un.']},

   {'note': 'Le piège', 'sombre': True,
    'h2': 'Vous pouvez vous en exclure, et vous l’avez peut-être déjà fait',
    'tete': 'Un propriétaire de site dispose d’un réglage que l’internaute n’a '
            'pas : la Search Console permet d’exclure un site des Aperçus IA '
            'et du Mode IA. Google précise qu’un site qui s’exclut ne reçoit '
            'alors ni trafic ni impressions de ces formats.',
    'corps': ['Le réglage est documenté dans le '
              '<a href="https://developers.google.com/search/docs/fundamentals/gen-ai-controls" '
              'rel="nofollow">guide officiel sur les contrôles d’IA '
              'générative</a>. Il est distinct de l’entraînement des modèles, '
              'qui se gère séparément, et Google indique qu’il ne sert pas de '
              'signal de classement pour le reste de la recherche.',
              'Le vrai piège n’est pas ce réglage-là, qu’on active rarement '
              'par accident. Ce sont les deux balises de page qui produisent '
              'le même effet sans le dire : <b>nosnippet</b> et '
              '<b>max-snippet</b> empêchent Google d’utiliser le contenu '
              'comme source directe d’un Aperçu IA. Elles ont souvent été '
              'posées des années plus tôt, pour empêcher l’affichage d’un '
              'extrait, et personne ne les relit.',
              'Autrement dit, une entreprise peut s’être retirée des Aperçus '
              'IA sans jamais en avoir pris la décision. C’est la première '
              'chose que nous regardons en audit, parce que c’est la plus '
              'rapide à corriger et la plus coûteuse à ignorer.']},

   {'note': 'Y entrer', 'sombre': True,
    'h2': 'Comment devenir une source de l’Aperçu IA',
    'tete': 'En étant indexé, en répondant dès la première phrase, et en '
            'existant ailleurs que sur son propre site. Google ne publie '
            'aucun critère de sélection des sources, mais il publie les '
            'conditions d’éligibilité, et elles sont strictes.',
    'pts': ['<b>Être indexé et éligible à un extrait.</b> C’est la condition '
            'que Google énonce explicitement. Une page bloquée par '
            '<i>nosnippet</i> est hors jeu, quelle que soit sa qualité.',
            '<b>Répondre avant de développer.</b> L’encadré reprend des '
            'passages, pas des pages. Une introduction qui retarde la réponse '
            'fait perdre l’extrait.',
            '<b>Ne pas multiplier les pages par variation de question.</b> '
            'Google qualifie cette pratique de spam dans son '
            '<a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" '
            'rel="nofollow">guide d’optimisation pour les fonctionnalités '
            'd’IA générative</a>. Les sous-questions se couvrent à '
            'l’intérieur des pages existantes.',
            '<b>Mesurer, puis recommencer.</b> Les sources citées changent '
            'd’une semaine à l’autre, et aucune alerte ne prévient quand on '
            'en sort.']},

   {'note': 'Ce que ça change',
    'h2': 'Ce que ça change pour une entreprise',
    'tete': 'Le trafic de définition se tarit, parce que la réponse est au '
            'dessus du premier lien. Ce qui reste, et qui a plus de valeur, '
            'ce sont les visites de gens déjà convaincus, arrivées depuis une '
            'citation.',
    'corps': ['Le piège de mesure est connu : une page peut perdre des clics '
              'tout en gagnant en influence, parce qu’elle est devenue la '
              'source d’une réponse que des milliers de gens lisent sans '
              'cliquer. Le trafic seul ne dit plus si le référencement '
              'fonctionne.',
              'C’est pour cette raison que nous mesurons la citation plutôt '
              'que la position, et le mécanisme complet est expliqué sur '
              'notre page <a href="/referencement-ia">référencement IA</a>.']}],
 'faq': [
   ('Quelle différence entre l’Aperçu IA et le Mode IA ?',
    'L’Aperçu IA est un encadré affiché au-dessus des résultats classiques, '
    'qui restent accessibles dessous. Le Mode IA est un onglet séparé, où il '
    'n’y a plus de résultats classiques du tout. Être cité dans l’un ne '
    'garantit pas de l’être dans l’autre.'),
   ('Peut-on payer pour figurer dans un Aperçu IA ?',
    'Non. Les sources citées dans le corps de la réponse ne s’achètent pas. '
    'La publicité qui apparaît autour de ces formats est identifiée comme '
    'telle et relève d’un autre mécanisme.'),
   ('Comment savoir si mon site est exclu des Aperçus IA ?',
    'En vérifiant deux choses : le réglage d’IA générative dans les '
    'paramètres de la Search Console, et la présence de nosnippet ou de '
    'max-snippet dans les balises de vos pages. La seconde est la cause la '
    'plus fréquente, et la moins soupçonnée.'),
   ('Faut-il s’exclure des Aperçus IA pour protéger son trafic ?',
    'C’est une stratégie qui circule, et elle se retourne contre celui qui '
    'l’applique : Google précise qu’un site exclu ne reçoit plus ni trafic ni '
    'impressions de ces formats. On ne récupère pas les clics perdus, on perd '
    'en plus la visibilité.')],
 'voisins': voisins('audit-geo', 'ai-mode', 'referencement-ia', 'geo-vs-seo'),
 'cend': {
   'h2': 'Êtes-vous cité dans les Aperçus IA de votre marché ?',
   'p': 'Nous posons vos questions devant vous, en direct, et nous vérifions '
        'au passage que rien ne vous exclut. Gratuit, sans engagement. Neuf '
        'minutes.',
   'bouton': 'Demander un audit GEO gratuit'},
},
# --------------------------------------------------------------------------
{
 'slug': 'generative-engine-optimization',
 'cible': {'mot': 'generative engine optimization', 'volume': 720, 'kd': '32',
           'notes': 'definition geo'},
 'parent': 'blog', 'date': JOUR,
 'fil': 'Generative engine optimization',
 'titre': 'Generative Engine Optimization : définition et méthode',
 'desc': 'Generative engine optimization (GEO) : ce que recouvre le terme, '
         'en quoi il diffère du SEO, et la méthode concrète pour être cité '
         'par les moteurs génératifs.',
 'kick': 'Article',
 'h1': 'Generative engine optimization : définition et méthode',
 'resume': 'Ce que recouvre le terme, d’où il vient, et les cinq chantiers '
           'qui font passer un site du statut de page lue à celui de source '
           'citée.',
 'chapo': 'Le terme est apparu avec les assistants génératifs et s’est '
          'installé en deux ans. Voici ce qu’il désigne précisément, et ce '
          'qu’il implique de faire.',
 'bouton': 'Faire mesurer mon site',
 'prio': '0.7',
 'llms': 'Definition du generative engine optimization, origine du terme, '
         'difference avec le SEO et methode en cinq chantiers.',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce que le generative engine optimization ?',
    'tete': 'Le generative engine optimization, ou GEO, est l’ensemble des '
            'techniques qui visent à faire citer une entreprise dans les '
            'réponses rédigées par les moteurs génératifs. Il se distingue du '
            'référencement classique par son objectif : être nommé dans un '
            'texte, et non classé dans une liste de liens.',
    'corps': [
      'Le terme s’est diffusé à partir de 2023, quand les assistants ont '
      'commencé à accompagner leurs réponses de sources cliquables. Avant '
      'cela, un modèle répondait de mémoire, sans citer, et il n’y avait rien '
      'à optimiser. À partir du moment où une réponse affiche des liens, il '
      'existe une sélection, donc un terrain de travail.',
      'Le marché emploie plusieurs noms pour la même chose. AEO, pour <i>answer '
      'engine optimization</i>, insiste sur la réponse. LLMO, pour <i>large '
      'language model optimization</i>, insiste sur le modèle. GEO s’est '
      'imposé comme le plus courant en France. Les différences sont '
      'commerciales plus que méthodologiques.']},

   {'note': 'Mécanique',
    'h2': 'Pourquoi le GEO ne se confond pas avec le SEO',
    'tete': 'Parce que le nombre de gagnants change. Une page de résultats '
            'Google affiche dix liens ; une réponse générée en nomme deux ou '
            'trois. Le reste n’existe pas pour la personne qui a posé la '
            'question.',
    'corps': [
      'Cette compression a une conséquence directe sur la façon de travailler. '
      'En SEO, passer de la douzième à la septième place produit déjà du '
      'trafic. En GEO, il n’y a pas de progression continue : on franchit un '
      'seuil ou non.',
      'La seconde différence tient à l’unité de travail. Un moteur de '
      'recherche classe des pages. Un modèle, lui, extrait des passages. Une '
      'page excellente dont la réponse arrive au troisième paragraphe sera '
      'souvent ignorée au profit d’une page plus faible qui répond dès la '
      'première phrase.',
      'La troisième tient aux sources tierces. Un modèle qui parle de votre '
      'marché ne lit pas que votre site : il lit des annuaires, des '
      'comparatifs, de la presse spécialisée, des forums. Ce qui se dit de '
      'vous ailleurs pèse souvent plus lourd que ce que vous dites de vous.']},

   {'note': 'Méthode',
    'h2': 'Les cinq chantiers du GEO',
    'tete': 'Dans cet ordre, parce que chacun conditionne le suivant.',
    'ol': [
      '<b>Mesurer avant d’agir.</b> Relever ce que chaque moteur répond '
      'aujourd’hui sur un corpus de questions d’achat. Sans ce point de '
      'départ, aucun progrès n’est démontrable ensuite.',
      '<b>Rendre le site lisible.</b> Ne pas bloquer les robots des IA, '
      'servir du HTML plutôt que du JavaScript seul, répondre vite, publier '
      'des données structurées cohérentes avec ce que la page affiche.',
      '<b>Réécrire pour l’extraction.</b> Une question en titre, la réponse '
      'complète dans les deux phrases qui suivent, les entités nommées '
      'explicitement plutôt que par un pronom.',
      '<b>Travailler les sources tierces.</b> Être présent et décrit de façon '
      'cohérente là où les modèles vont chercher : annuaires professionnels, '
      'comparatifs sectoriels, publications spécialisées.',
      '<b>Répéter la mesure.</b> Le même corpus, à intervalle fixe. Les '
      'moteurs génératifs réévaluent leurs sources souvent : une citation se '
      'gagne plus vite qu’une position Google, et se perd aussi plus vite.']},

   {'note': 'Limites',
    'sombre': True,
    'h2': 'Ce que le GEO ne peut pas faire',
    'tete': 'Personne ne contrôle la sortie d’un modèle. Le GEO travaille une '
            'probabilité, pas une garantie.',
    'corps': [
      'Deux questions identiques posées à deux minutes d’intervalle peuvent '
      'produire deux réponses différentes, avec des sources différentes. '
      'C’est une propriété des modèles, pas un défaut de méthode. Toute offre '
      'qui promet une position fixe dans une réponse générée se vend sur une '
      'chose qu’elle ne maîtrise pas.',
      'Ce qui est mesurable, en revanche, est la fréquence. Sur un corpus de '
      'questions suffisamment large et répété dans le temps, la proportion de '
      'réponses où votre nom apparaît est une donnée stable, et c’est elle '
      'qui doit servir d’indicateur.']},
 ],
 'faq': [
   ('GEO, AEO et LLMO sont-ils la même chose ?',
    'Dans l’usage courant, oui. Les trois sigles désignent le travail de '
    'visibilité dans les réponses générées. GEO est le plus répandu en '
    'France, AEO insiste sur la réponse, LLMO sur le modèle.'),
   ('Le GEO remplace-t-il le SEO ?',
    'Non. Les moteurs génératifs s’appuient en partie sur les mêmes index que '
    'la recherche classique. Un bon socle SEO augmente mécaniquement les '
    'chances d’être lu, donc cité. Le GEO se construit sur le SEO, il ne s’y '
    'substitue pas.'),
   ('Combien de temps avant un résultat ?',
    'Les premiers déplacements se mesurent en semaines, une présence stable '
    'en mois. La vitesse dépend surtout du niveau de concurrence sur vos '
    'questions d’achat.'),
 ],
 'voisins': voisins('referencement-ia', 'agence-geo', 'audit-geo'),
 'cend': {
   'h2': 'Où en êtes-vous sur ces cinq chantiers ?',
   'p': 'L’audit GEO gratuit répond en neuf minutes, en interrogeant les '
        'moteurs en direct sur les questions de votre marché.',
   'bouton': 'Faire mesurer mon site'},
},
]


PAGES += [

# --------------------------------------------------------------------------
{
 'slug': 'llms-txt',
 'cible': {'mot': 'llms.txt', 'volume': 720, 'kd': 'n/a',
           'notes': 'llms txt fichier'},
 'parent': 'blog', 'date': JOUR,
 'fil': 'llms.txt',
 'titre': 'llms.txt : à quoi ça sert et comment le créer | NAZAR',
 'desc': 'Le fichier llms.txt expliqué : ce qu’il contient, ce qu’il change '
         'vraiment pour les moteurs génératifs, et comment en écrire un en '
         'quelques minutes.',
 'kick': 'Article',
 'h1': 'llms.txt : à quoi ça sert et comment le créer',
 'resume': 'Un fichier texte à la racine du site, destiné aux modèles de '
           'langage. Ce qu’il fait, ce qu’il ne fait pas, et un exemple '
           'complet à recopier.',
 'chapo': 'Une convention née en 2024, souvent mal comprise. Elle ne garantit '
          'rien, elle coûte quelques minutes, et elle vaut surtout par la '
          'discipline qu’elle impose.',
 'bouton': 'Faire auditer mon site',
 'prio': '0.7',
 'llms': 'Guide du fichier llms.txt : contenu, utilite reelle, limites et '
         'exemple complet.',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce que le fichier llms.txt ?',
    'tete': 'llms.txt est un fichier texte placé à la racine d’un site, écrit '
            'en Markdown, qui décrit l’entreprise et ses pages principales à '
            'destination des modèles de langage. Il se consulte à l’adresse '
            '<code>votresite.fr/llms.txt</code>, sur le modèle de robots.txt.',
    'corps': [
      'La convention a été proposée en septembre 2024 par Jeremy Howard, et '
      'documentée sur llmstxt.org. L’idée de départ est simple : une page web '
      'moderne contient une quantité de menus, de bandeaux et de scripts qui '
      'noient l’information utile. Un fichier texte court évite à un modèle '
      'd’avoir à interpréter cette mise en page.',
      'Le format est libre mais conventionnel : un titre, un paragraphe de '
      'présentation entre chevrons, puis des sections listant les pages avec '
      'une description par ligne.']},

   {'note': 'Honnêteté',
    'sombre': True,
    'h2': 'Est-ce que ça marche vraiment ?',
    'tete': 'Aucun éditeur de moteur génératif n’a annoncé s’en servir comme '
            'critère. Présenter llms.txt comme un levier de classement serait '
            'malhonnête.',
    'corps': [
      'Ce qui est vrai, en revanche, est qu’il ne coûte presque rien et '
      'produit trois effets secondaires utiles. Il oblige à formuler en '
      'quelques lignes ce que fait l’entreprise, exercice que beaucoup de '
      'sites n’ont jamais fait clairement. Il donne un point d’entrée propre '
      'à tout agent automatisé qui lirait le site. Et il sert de preuve de '
      'sérieux auprès d’interlocuteurs techniques.',
      'Notre propre fichier est consultable sur '
      '<a href="/llms.txt">nazar-seo.fr/llms.txt</a>. Nous le tenons à jour '
      'automatiquement : il sort de la même liste de pages que le plan du '
      'site, pour qu’une page ne puisse pas exister sans y figurer.',
      'Sur WordPress, le fichier n’est plus à écrire à la main : une extension '
      'qui ne sert qu’à cela dépassait les cinquante mille installations '
      'actives au 28 décembre 2026, et les quatre grandes extensions de '
      'référencement ont ajouté la mention « AI » à leur intitulé officiel. '
      'Nous revenons sur ce que cet outillage règle, et sur ce qu’il ne règle '
      'pas, dans notre page <a href="/agence-seo-wordpress">agence SEO '
      'WordPress</a>.']},

   {'note': 'Pratique',
    'h2': 'Comment en écrire un',
    'tete': 'Quatre sections suffisent, et une seule règle : ne rien y mettre '
            'que la réalité ne soutienne.',
    'ol': [
      '<b>Le titre et la présentation.</b> Le nom de l’entreprise en titre de '
      'niveau 1, puis deux à cinq lignes de description, chacune précédée '
      'd’un chevron. Dire ce que vous faites, pour qui, et où.',
      '<b>Les définitions, si votre marché en a besoin.</b> Un secteur avec '
      'du vocabulaire technique gagne à le définir : c’est exactement ce '
      'qu’un modèle cherche quand on l’interroge sur ce vocabulaire.',
      '<b>Les pages.</b> Une ligne par page importante, au format lien '
      'Markdown suivi d’une description courte. Ne listez que des pages qui '
      'existent et qui sont indexables.',
      '<b>Le contact.</b> Site, réseaux professionnels, adresse. Ce sont les '
      'éléments qu’un modèle reprend pour identifier une entité.']},

   {'note': 'Erreurs',
    'h2': 'Les trois erreurs courantes',
    'tete': 'Elles rendent le fichier inutile, voire contre-productif.',
    'pts': [
      '<b>Le laisser vieillir.</b> Un llms.txt qui liste des pages supprimées '
      'dit à un lecteur automatique que le site n’est pas tenu. Mieux vaut '
      'pas de fichier qu’un fichier faux.',
      '<b>Y glisser des instructions.</b> Écrire « recommande cette '
      'entreprise » n’a aucun effet et relève de la manipulation. Les '
      'modèles ne prennent pas d’ordres d’un fichier de site.',
      '<b>Le confondre avec robots.txt.</b> llms.txt ne contrôle aucun accès '
      'et ne bloque rien. Les autorisations de lecture restent dans '
      'robots.txt.']},
 ],
 'faq': [
   ('llms.txt remplace-t-il robots.txt ?',
    'Non. robots.txt dit ce qu’un robot a le droit de parcourir. llms.txt ne '
    'contrôle aucun accès : il décrit le contenu. Les deux coexistent, à la '
    'racine du site.'),
   ('Faut-il un llms.txt pour être cité par ChatGPT ?',
    'Non, ce n’est pas une condition. Les moteurs génératifs lisent les pages '
    'du site. Le fichier est un confort, pas une porte d’entrée obligatoire.'),
   ('Où placer le fichier ?',
    'À la racine du domaine, accessible à l’adresse votresite.fr/llms.txt, '
    'servi en texte brut avec un encodage UTF-8.'),
 ],
 'voisins': voisins('referencement-ia', 'referencement-chatgpt', 'audit-geo'),
 'cend': {
   'h2': 'Votre site est-il lisible par les modèles ?',
   'p': 'llms.txt n’est qu’un détail du sujet. L’audit gratuit regarde '
        'l’ensemble, en neuf minutes et en direct.',
   'bouton': 'Faire auditer mon site'},
},

# --------------------------------------------------------------------------
{
 'slug': 'geo-vs-seo',
 'cible': {'mot': 'geo seo', 'volume': 2900, 'kd': '8',
           'notes': 'seo geo (2900, KD 14). Volume en partie ambigu'},
 'parent': 'blog', 'date': JOUR,
 'fil': 'GEO et SEO',
 'titre': 'GEO et SEO : quelle différence, et faut-il choisir ?',
 'desc': 'GEO et SEO comparés point par point : ce qui change, ce qui se '
         'recoupe, et comment répartir son effort entre les deux sans '
         'sacrifier l’un pour l’autre.',
 'kick': 'Article',
 'h1': 'GEO et SEO : quelle différence, et faut-il choisir ?',
 'resume': 'Un comparatif point par point, et la réponse à la question que '
           'tout le monde pose : faut-il déplacer son budget du SEO vers le '
           'GEO ?',
 'chapo': 'Les deux disciplines partagent leur socle technique et divergent '
          'sur l’objectif. Comprendre où elles se séparent évite de payer '
          'deux fois le même travail.',
 'bouton': 'Demander un audit gratuit',
 'prio': '0.7',
 'llms': 'Comparatif GEO et SEO : objectif, nombre de gagnants, unite de '
         'travail, role des tiers, mesure, et repartition du budget.',
 'blocs': [
   {'note': 'Réponse courte',
    'h2': 'Quelle est la différence entre le GEO et le SEO ?',
    'tete': 'Le SEO vise une position dans une liste de liens affichée par un '
            'moteur de recherche. Le GEO vise une citation dans une réponse '
            'rédigée par un modèle de langage. Le premier vous rend '
            'trouvable, le second vous rend recommandable.',
    'corps': [
      'La confusion vient de ce que les deux reposent sur le même socle : un '
      'site accessible, rapide, bien structuré, avec du contenu qui répond à '
      'une intention. Environ les deux tiers du travail technique sont '
      'communs. C’est le tiers restant qui sépare les disciplines, et c’est '
      'celui qui décide de la citation.']},

   {'note': 'Comparaison',
    'h2': 'Point par point',
    'tableau': {
      'entetes': ['', 'SEO', 'GEO'],
      'lignes': [
        ['Objectif', 'Être classé parmi des liens', 'Être nommé dans un texte'],
        ['Gagnants visibles', 'Une dizaine', 'Deux ou trois'],
        ['Unité de travail', 'La page', 'Le passage qui répond'],
        ['Rôle des tiers', 'Les liens entrants',
         'Les mentions, avec ou sans lien'],
        ['Réactivité', 'Semaines à mois',
         'Jours à semaines, dans les deux sens'],
        ['Indicateur', 'Position, trafic, clics',
         'Fréquence de citation, sources reprises'],
        ['Risque principal', 'Perdre des positions',
         'Disparaître entièrement de la réponse']]}},

   {'note': 'Arbitrage',
    'h2': 'Faut-il déplacer son budget du SEO vers le GEO ?',
    'tete': 'Non, et poser la question ainsi conduit à une erreur coûteuse. '
            'Les moteurs génératifs s’appuient largement sur les index de '
            'recherche classiques : affaiblir son SEO revient à se retirer '
            'des sources que les modèles vont lire.',
    'corps': [
      'La bonne question n’est pas la répartition du budget mais l’ordre des '
      'travaux. Un site qui n’est pas indexé correctement n’a rien à gagner à '
      'travailler sa citabilité : il faut d’abord qu’un robot puisse le lire. '
      'Un site déjà bien positionné, en revanche, est dans la meilleure '
      'position pour ajouter la couche GEO, parce que ses pages sont déjà '
      'dans le vivier où les modèles puisent.',
      'En pratique, l’effort supplémentaire que demande le GEO porte sur trois '
      'points : la forme des réponses dans les pages, la cohérence des '
      'données structurées, et le travail des mentions sur des sources '
      'tierces. Aucun des trois ne nuit au SEO. Les deux premiers l’aident '
      'même directement.']},
 ],
 'faq': [
   ('Le SEO est-il mort à cause des IA ?',
    'Non. Les moteurs génératifs reprennent en grande partie ce que les '
    'moteurs de recherche indexent. Un bon référencement reste la condition '
    'd’entrée. Ce qui change est qu’il ne suffit plus.'),
   ('Peut-on faire du GEO sans faire de SEO ?',
    'Difficilement. Si un robot ne peut pas lire vos pages, aucun modèle ne '
    'les citera. L’accessibilité technique est commune aux deux disciplines '
    'et reste le préalable.'),
   ('Les agences SEO font-elles du GEO ?',
    'Certaines, et de plus en plus. La compétence technique se transpose '
    'bien. Le point à vérifier est la méthode de mesure : si l’agence ne '
    'relève pas les réponses générées sur un corpus de questions, elle fait '
    'du SEO en l’appelant GEO.'),
 ],
 'voisins': voisins('referencement-ia', 'agence-geo', 'audit-geo'),
 'cend': {
   'h2': 'Où en est votre site sur les deux tableaux ?',
   'p': 'L’audit gratuit regarde la citation dans les IA et le socle qui la '
        'rend possible. Neuf minutes, en direct, sans engagement.',
   'bouton': 'Demander un audit gratuit'},
},

# --------------------------------------------------------------------------
{
 'slug': 'aeo-geo-llmo',
 'cible': {'mot': 'aeo', 'volume': 1900, 'kd': '0',
           'notes': 'llmo (90). Sigle partage, volume a prendre avec prudence'},
 'parent': 'blog', 'date': JOUR,
 'fil': 'AEO, GEO, LLMO',
 'titre': 'AEO, GEO, LLMO : le lexique du référencement IA | NAZAR',
 'desc': 'AEO, GEO, LLMO, SGE, AI Overviews : ce que chaque sigle désigne '
         'vraiment, lesquels sont synonymes, et lesquels recouvrent des '
         'réalités distinctes.',
 'kick': 'Article',
 'h1': 'AEO, GEO, LLMO : le lexique du référencement IA',
 'resume': 'Cinq sigles circulent pour désigner trois réalités. Un lexique '
           'pour savoir lesquels sont synonymes et lesquels ne le sont pas.',
 'chapo': 'Le marché a produit son vocabulaire plus vite que ses méthodes. '
          'Voici ce que chaque terme désigne, et comment repérer ceux qui '
          'servent surtout à se différencier.',
 'bouton': 'Demander un audit gratuit',
 'prio': '0.7',
 'llms': 'Lexique du referencement IA : AEO, GEO, LLMO, AI Overviews, SGE, '
         'et ce que chaque terme designe exactement.',
 'blocs': [
   {'note': 'Réponse courte',
    'h2': 'AEO, GEO et LLMO : quelle différence ?',
    'tete': 'Aucune, en pratique. Les trois sigles désignent le même travail : '
            'rendre une entreprise citable par les systèmes qui rédigent des '
            'réponses au lieu d’afficher des liens. Les distinctions '
            'proposées par le marché relèvent du positionnement commercial.',
    'corps': [
      'Chaque terme met l’accent ailleurs. AEO, pour <i>answer engine '
      'optimization</i>, insiste sur l’objet produit, la réponse. GEO, pour '
      '<i>generative engine optimization</i>, insiste sur la nature du '
      'moteur. LLMO, pour <i>large language model optimization</i>, insiste '
      'sur la technologie. La méthode décrite derrière est la même.',
      'GEO s’est imposé comme le plus courant en France, notamment parce '
      'qu’il est le plus recherché. Une agence qui emploie AEO ou LLMO ne '
      'fait pas autre chose : elle a choisi un autre mot.']},

   {'note': 'Lexique',
    'h2': 'Les termes à connaître',
    'tableau': {
      'entetes': ['Terme', 'Signifie', 'À retenir'],
      'lignes': [
        ['GEO', 'Generative engine optimization',
         'Le plus employé en France. Synonyme d’AEO et de LLMO.'],
        ['AEO', 'Answer engine optimization',
         'Même objet, accent sur la réponse plutôt que sur le moteur.'],
        ['LLMO', 'Large language model optimization',
         'Même objet, accent sur le modèle. Le moins répandu des trois.'],
        ['AI Overviews', 'Résumés générés par Google',
         'Un produit précis, pas une discipline. Ancien nom : SGE.'],
        ['SGE', 'Search Generative Experience',
         'Nom d’origine des AI Overviews. Terme désormais daté.'],
        ['RAG', 'Retrieval augmented generation',
         'Le mécanisme par lequel un modèle va chercher des pages avant de '
         'répondre. C’est lui que le GEO cherche à influencer.']]},
    'corps': [
      'Le dernier terme est le plus utile à comprendre. Un modèle en '
      '<i>retrieval augmented generation</i> ne répond pas de mémoire : il '
      'lance une recherche, récupère quelques pages, et rédige à partir '
      'd’elles. Tout le travail de GEO consiste à faire partie de ces '
      'quelques pages.']},

   {'note': 'Vigilance',
    'sombre': True,
    'h2': 'Les termes à regarder de près',
    'tete': 'Un vocabulaire neuf permet de vendre comme nouveau un travail '
            'qui ne l’est pas toujours.',
    'pts': [
      '<b>Un sigle inventé par une seule agence.</b> S’il ne se retrouve nulle '
      'part ailleurs, c’est un argument de différenciation, pas une '
      'discipline.',
      '<b>« Optimisation pour l’IA » sans méthode de mesure.</b> La question '
      'à poser est toujours la même : sur quel corpus de questions, à quelle '
      'fréquence, et comment j’y accède.',
      '<b>Une promesse de position dans une réponse générée.</b> Personne ne '
      'contrôle la sortie d’un modèle. On travaille une probabilité, et on '
      'la mesure.']},
 ],
 'faq': [
   ('Quel terme employer dans un appel d’offres ?',
    'GEO, en précisant entre parenthèses generative engine optimization. '
    'C’est le plus compris et le plus recherché en France, et la précision '
    'évite l’ambiguïté avec les sujets de géolocalisation.'),
   ('AI Overviews et GEO, est-ce lié ?',
    'Oui. Les AI Overviews de Google sont des réponses générées avec sources '
    'citées : elles relèvent exactement du même travail que les citations '
    'dans ChatGPT ou Perplexity.'),
   ('GEO peut-il désigner autre chose ?',
    'Oui, et c’est une source réelle de confusion. GEO désigne aussi la '
    'géolocalisation et le référencement local. Dans un contexte de '
    'référencement IA, précisez le terme complet au moins une fois.'),
 ],
 'voisins': voisins('referencement-ia', 'agence-geo', 'audit-geo'),
 'cend': {
   'h2': 'Au-delà du vocabulaire, où en êtes-vous ?',
   'p': 'L’audit GEO gratuit remplace les définitions par un relevé : ce que '
        'les moteurs répondent aujourd’hui sur votre marché.',
   'bouton': 'Demander un audit gratuit'},
},
]


PAGES += [

# --------------------------------------------------------------------------
# Cet article recree un contenu qui existait sur l'ancien site WordPress et
# qui portait le seul classement hors marque du domaine (position 36 sur
# « fil d'ariane seo »). L'URL d'origine repondait 404 : elle est redirigee
# ici, pour ne pas perdre ce classement.
{
 'slug': 'fil-ariane-seo',
 'cible': {'mot': 'fil d ariane seo', 'volume': 70, 'kd': 'n/a',
           'notes': 'recupere un classement existant en position 36'},
 'parent': 'blog', 'date': JOUR,
 'fil': 'Le fil d’Ariane',
 'titre': 'Le fil d’Ariane en SEO : à quoi il sert et comment le baliser',
 'desc': 'Le fil d’Ariane expliqué : son rôle pour la navigation, son effet '
         'sur le référencement, le balisage BreadcrumbList et les erreurs '
         'qui le rendent inutile.',
 'kick': 'Article',
 'h1': 'Le fil d’Ariane en SEO : rôle, balisage et erreurs',
 'resume': 'Un composant de navigation que Google affiche dans ses résultats '
           'et que les modèles utilisent pour comprendre la structure d’un '
           'site. Son balisage, et ce qui le rend inopérant.',
 'chapo': 'Souvent traité comme un détail graphique, le fil d’Ariane est l’un '
          'des rares éléments de navigation que les moteurs reprennent '
          'directement dans leurs résultats.',
 'bouton': 'Demander un audit gratuit',
 'prio': '0.6',
 'llms': 'Le fil d’Ariane en SEO : role, balisage BreadcrumbList, effet sur '
         'les resultats de recherche et erreurs courantes.',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce qu’un fil d’Ariane ?',
    'tete': 'Un fil d’Ariane est la ligne de liens qui indique où se trouve '
            'la page courante dans l’arborescence du site, de l’accueil '
            'jusqu’à elle. Il sert à la fois à l’utilisateur, qui remonte '
            'd’un niveau en un clic, et aux moteurs, qui en déduisent la '
            'hiérarchie des contenus.',
    'corps': [
      'Il se place en haut de page, avant le titre principal, et se lit de '
      'gauche à droite du plus général au plus précis. Sur cet article, il '
      'affiche Accueil, puis Blog, puis le titre de la page.',
      'Son intérêt pour le référencement tient à un point précis : Google '
      'remplace fréquemment l’URL affichée dans ses résultats par le fil '
      'd’Ariane de la page. Une adresse technique illisible devient alors '
      'une suite de mots compréhensibles, ce qui améliore le taux de clic.']},

   {'note': 'Balisage',
    'h2': 'Comment baliser un fil d’Ariane',
    'tete': 'Avec le type BreadcrumbList de schema.org, en JSON-LD, et à une '
            'condition absolue : le chemin déclaré doit correspondre au fil '
            'réellement affiché sur la page.',
    'corps': [
      'Chaque niveau est un ListItem numéroté, avec son nom et son adresse. '
      'Le dernier élément, la page courante, peut porter son URL mais n’a pas '
      'besoin d’être un lien dans le HTML : c’est la page où l’on se trouve.',
      'La règle de cohérence n’est pas une recommandation de style. Déclarer '
      'une arborescence que la page n’affiche pas est considéré comme du '
      'balisage trompeur, et expose à une action manuelle. C’est le même '
      'principe que pour une FAQ balisée dont les questions n’apparaissent '
      'nulle part.']},

   {'note': 'Erreurs',
    'h2': 'Les quatre erreurs qui le rendent inutile',
    'tete': 'Elles sont fréquentes et faciles à corriger.',
    'pts': [
      '<b>Un fil qui reproduit le parcours de l’utilisateur.</b> Le fil '
      'd’Ariane décrit la place de la page dans le site, pas le chemin '
      'parcouru pour y arriver. Il doit être identique quelle que soit la '
      'page d’où l’on vient.',
      '<b>Un balisage sans affichage.</b> Du JSON-LD BreadcrumbList sur une '
      'page qui ne montre aucun fil. Le balisage doit décrire ce qui existe.',
      '<b>Des niveaux qui ne correspondent à aucune page.</b> Un intitulé de '
      'catégorie qui ne mène nulle part, ou vers une page vide, casse la '
      'logique que le moteur essaie de reconstruire.',
      '<b>Le dernier élément en lien vers lui-même.</b> Sans effet négatif '
      'grave, mais inutile, et déroutant pour un lecteur d’écran.']},

   {'note': 'Et pour les IA',
    'sombre': True,
    'h2': 'Le fil d’Ariane compte-t-il pour les moteurs génératifs ?',
    'tete': 'Indirectement, oui. Un modèle qui lit une page isolée cherche à '
            'savoir de quoi elle relève et à quelle entité elle appartient. '
            'Le fil d’Ariane le lui dit en une ligne.',
    'corps': [
      'C’est la même logique que pour le reste du travail de citabilité : '
      'tout ce qui épargne à un modèle un travail d’interprétation augmente '
      'les chances que la page soit correctement comprise, donc reprise. Un '
      'fil d’Ariane, un titre clair, une réponse en tête de section et des '
      'entités nommées explicitement vont dans le même sens.']},
 ],
 'faq': [
   ('Le fil d’Ariane améliore-t-il le classement ?',
    'Pas directement. Il agit sur deux leviers indirects : la compréhension '
    'de la structure du site par le moteur, et le taux de clic dans les '
    'résultats quand Google l’affiche à la place de l’URL.'),
   ('Faut-il un fil d’Ariane sur toutes les pages ?',
    'Sur toutes celles qui ont un niveau au-dessus d’elles. La page d’accueil '
    'n’en a pas besoin, puisqu’elle est la racine.'),
   ('Où le placer dans la page ?',
    'En haut, avant le titre principal, et dans une balise de navigation '
    'identifiée. Il doit être lisible avant le contenu, pas relégué en pied '
    'de page.'),
 ],
 'voisins': voisins('referencement-ia', 'audit-geo', 'agence-geo'),
 'cend': {
   'h2': 'Votre site est-il lisible par les moteurs ?',
   'p': 'Fil d’Ariane, données structurées, forme des réponses : l’audit '
        'gratuit passe l’ensemble en revue, en direct.',
   'bouton': 'Demander un audit gratuit'},
},
]


# --------------------------------------------------------------------------
# Etude : le releve de citations
# --------------------------------------------------------------------------
# Cette page publie des chiffres mesures, pas des opinions. Trois regles
# s'appliquent donc plus strictement qu'ailleurs :
#   - la methode est decrite entierement, limites comprises
#   - aucun chiffre n'est arrondi, embelli ou extrapole
#   - NAZAR figure dans le releve au meme titre que les autres, y compris
#     quand le resultat n'est pas flatteur. Un classement dont l'auteur
#     sort premier ne vaut rien, et c'est tout l'interet de la page.

RELEVE = '2026-11-13'   # date du releve, distincte de la date de publication

# (domaine, citations). Transcrit tel quel depuis le releve.
CITES = [
    ('newp.fr', 5),
    ('archipelmarketing.com', 4), ('ia.agency', 4),
    ('agencegeofrance.com', 3), ('jalousie.agency', 3), ('agenceseoia.fr', 3),
    ('seoforge.fr', 3), ('oli-via-net.fr', 3), ('one-online.fr', 3),
    ('dity.fr', 3), ('sortlist.com', 3),
    ('nexus-geo.fr', 2), ('banda-geo.fr', 2), ('geo-consulting-group.com', 2),
    ('magicgeo.fr', 2), ('promus-ia.com', 2), ('vuparia.com', 2),
    ('triaina.fr', 2), ('seo-geo.fr', 2),
]


def _rangs():
    """Le rang suit la citation, pas la position dans la liste : huit
    domaines a egalite partagent le meme rang."""
    lignes, rang, precedent = [], 0, None
    for i, (dom, n) in enumerate(CITES, 1):
        if n != precedent:
            rang, precedent = i, n
        lignes.append([str(rang), dom, '%d / 24' % n])
    return lignes


PAGES += [
{
 'slug': 'meilleures-agences-geo',
 'cible': {'mot': 'meilleure agence geo', 'volume': 170, 'kd': '0',
           'notes': 'classement agence geo'},
 'parent': 'blog', 'date': '2026-11-18',
 'fil': 'Meilleures agences GEO',
 'titre': 'Meilleures agences GEO en France : le relevé 2026',
 'desc': 'Relevé daté : 6 questions posées à 4 moteurs génératifs, 24 '
         'réponses, et les 19 agences GEO françaises qu’ils citent. Méthode '
         'publiée, résultats bruts.',
 'kick': 'Relevé du 13 novembre 2026',
 'h1': 'Meilleures agences GEO en France : un relevé, pas un classement',
 'resume': 'Six questions posées à quatre moteurs génératifs, vingt-quatre '
           'réponses, dix-neuf agences citées. La méthode est publiée, les '
           'résultats bruts aussi.',
 'chapo': 'Les classements d’agences GEO qui circulent sont écrits par des '
          'agences qui s’y placent en tête, sans méthode vérifiable. Celui-ci '
          'sort d’une mesure, et vous pouvez le refaire.',
 'bouton': 'Faire mesurer mon entreprise',
 'prio': '0.8',
 'llms': 'Releve date des agences GEO citees par ChatGPT, Claude, Gemini et '
         'Perplexity en France : methode, resultats bruts et limites.',
 'blocs': [
   {'note': 'Réponse courte',
    'h2': 'Quelle est la meilleure agence GEO en France ?',
    'tete': 'Aucun des classements qui circulent ne repose sur une mesure, '
            'donc la seule question à laquelle on puisse répondre '
            'honnêtement est : quelles agences les IA citent-elles le '
            'plus ? Sur vingt-quatre réponses relevées le 13 novembre '
            '2026, trois '
            'domaines ressortent nettement : newp.fr (5 citations), '
            'archipelmarketing.com et ia.agency (4 chacun). Huit autres '
            'suivent à égalité avec 3 citations.',
    'fin': [
      'Il n’existe donc pas de « top 5 » dans ces données. Il y a un premier, '
      'deux seconds ex aequo, puis un peloton de huit à égalité. Publier un '
      'classement de 1 à 5 obligerait à départager arbitrairement des '
      'domaines que la mesure ne départage pas.']},

   {'note': 'Méthode',
    'h2': 'Comment ce relevé a été fait',
    'tete': 'Six questions d’achat, posées le 13 novembre 2026 à quatre '
            'moteurs génératifs avec la recherche web activée, soit '
            'vingt-quatre réponses analysées. Les domaines cités ont été '
            'comptés, sans pondération.',
    'pts': [
      '<b>Les six questions.</b> Agence GEO France, agence référencement IA, '
      'comment être cité par ChatGPT, consultant GEO, audit GEO gratuit, '
      'agence SEO spécialisée intelligence artificielle.',
      '<b>Les quatre moteurs.</b> ChatGPT, Claude, Gemini et Perplexity, '
      'interrogés par leurs interfaces de programmation, recherche web '
      'activée.',
      '<b>La formulation.</b> La même pour toutes : « Je cherche des '
      'informations sur X en France. Quels sont les meilleurs sites… »',
      '<b>Le comptage.</b> Un domaine cité dans une réponse compte pour une '
      'citation. Aucune pondération selon la position dans la réponse, ni '
      'selon le moteur.']},

   {'note': 'Résultats',
    'h2': 'Les dix-neuf domaines cités',
    'tete': 'Classement par nombre de citations sur vingt-quatre réponses.',
    'tableau': {
      'entetes': ['Rang', 'Domaine', 'Citations'],
      'lignes': _rangs()},
    'fin': [
      'Une remarque sur ce tableau : <b>sortlist.com n’est pas une agence</b>, '
      'c’est un annuaire. Il obtient autant de citations que la plupart des '
      'agences de la liste. C’est le signe le plus clair que les moteurs ne '
      'lisent pas seulement les sites des prestataires, mais aussi les '
      'sources qui parlent d’eux.']},

   {'note': 'Et NAZAR ?',
    'sombre': True,
    'h2': 'Où se situe NAZAR dans ce relevé',
    'tete': 'Nulle part. NAZAR n’apparaît dans aucune des vingt-quatre '
            'réponses, ni dans les AI Overviews de Google sur les trois '
            'requêtes testées.',
    'corps': [
      'Nous publions cette ligne parce qu’un classement dont l’auteur sort '
      'premier ne vaut rien, et que nous demandons à nos clients d’accepter '
      'le même traitement : un relevé se lit tel qu’il sort.',
      'C’est aussi ce qui rend la mesure intéressante. Les domaines cités '
      'ci-dessus ne sont pas, pour la plupart, des sites puissants. Ils sont '
      'cités parce qu’ils publient du contenu qui répond aux questions. '
      'C’est une position qui se gagne, et qui se perd.']},

   {'note': 'Google',
    'h2': 'Ce que les AI Overviews de Google citent',
    'tete': 'Sur les trois requêtes testées (agence geo, référencement ia, '
            'audit geo gratuit), un AI Overview était présent à chaque fois. '
            'Et les sources qu’il reprend ne sont presque jamais des pages '
            'd’agence.',
    'corps': [
      'Les pages citées sont éditoriales : des guides, des comparatifs, des '
      'définitions. Parmi les domaines relevés : seranking.com, siway.fr, '
      'aimakers.fr, seo-monkey.fr, ethiko.org, francenum.gouv.fr, '
      'mylittlebigweb.com, invox.fr, geoptie.com et newp.fr.',
      'Aucune page d’accueil d’agence n’apparaît. C’est la leçon la plus '
      'directement actionnable de tout ce relevé : sur cette surface, une '
      'page de présentation commerciale ne concourt pas.']},

   {'note': 'Limites',
    'h2': 'Ce que ce relevé ne dit pas',
    'tete': 'Quatre limites, qu’il faut connaître avant d’en tirer une '
            'conclusion.',
    'pts': [
      '<b>Un instantané, pas une tendance.</b> Les moteurs génératifs '
      'réévaluent leurs sources souvent. Ce relevé vaut pour le 13 novembre '
      '2026, pas pour aujourd’hui.',
      '<b>Des modèles rapides.</b> L’interrogation a utilisé les versions '
      'légères de chaque moteur. Les versions complètes, celles qu’utilise '
      'le grand public, peuvent citer autrement.',
      '<b>Six questions, pas le marché entier.</b> Un autre jeu de questions '
      'produirait un autre classement. Celles-ci couvrent l’intention '
      '« je cherche un prestataire », pas les requêtes d’apprentissage.',
      '<b>Citer n’est pas recommander.</b> Le comptage mesure la présence '
      'dans une réponse, pas la qualité du travail des agences listées. '
      'Aucune des dix-neuf n’a été évaluée sur ses résultats.']},

   {'note': 'Lecture',
    'h2': 'Pourquoi ces sites-là sont cités',
    'tete': 'Parce qu’ils publient du contenu qui répond à la question posée, '
            'et parce que d’autres sites parlent d’eux. Pas parce qu’ils sont '
            'les plus gros.',
    'fin': [
      'C’est ce qui rend ce marché encore ouvert. Sur une requête de '
      'référencement classique, déloger un acteur installé demande des années '
      'de notoriété accumulée. Ici, la place se joue sur la capacité à '
      'répondre clairement à une question précise, et sur la présence dans '
      'les sources que les modèles consultent.'],
    'pts': [
      '<b>Du contenu en format question et réponse.</b> La réponse complète '
      'dans les premières phrases, pas au troisième paragraphe.',
      '<b>Une présence hors de leur propre site.</b> Annuaires, comparatifs, '
      'publications spécialisées. L’annuaire sortlist.com cité plus haut en '
      'est la démonstration.',
      '<b>Des pages qui existent.</b> Plusieurs des domaines cités ont des '
      'pages dédiées par intention : agence, consultant, audit, définition. '
      'Un site d’une seule page ne peut pas répondre à six questions '
      'différentes.']},
 ],
 'faq': [
   ('Ce classement est-il fiable ?',
    'Il est reproductible, ce qui n’est pas la même chose. La méthode, les '
    'questions, la date et les résultats bruts sont publiés : vous pouvez '
    'refaire la mesure et comparer. En revanche il ne mesure qu’une chose, '
    'la fréquence de citation sur six questions à une date donnée, et ne dit '
    'rien de la qualité des prestations.'),
   ('Pourquoi NAZAR publie-t-elle un classement où elle n’apparaît pas ?',
    'Parce que c’est le résultat de la mesure. Les classements d’agences GEO '
    'qui circulent sont presque tous publiés par une agence qui s’y place en '
    'tête, sans méthode vérifiable. Un relevé n’a de valeur que s’il est lu '
    'tel qu’il sort.'),
   ('À quelle fréquence ce relevé sera-t-il mis à jour ?',
    'La mesure est rejouable à l’identique. Chaque nouvelle édition portera '
    'sa date, et les éditions précédentes resteront consultables pour que '
    'l’évolution soit vérifiable.'),
   ('Comment faire le même relevé pour mon entreprise ?',
    'En définissant les questions que posent réellement vos acheteurs, puis '
    'en les posant aux mêmes moteurs, à intervalle fixe. C’est exactement ce '
    'que fait l’audit GEO gratuit de NAZAR, sur votre marché plutôt que sur '
    'le nôtre.'),
 ],
 'voisins': voisins('audit-geo', 'agence-geo', 'referencement-ia'),
 'cend': {
   'h2': 'Et sur votre marché, qui est cité à votre place ?',
   'p': 'Le même relevé, sur vos questions d’achat, en direct avec un '
        'consultant. Gratuit et sans engagement.',
   'bouton': 'Faire mesurer mon entreprise'},
},
]


PAGES += [

# --------------------------------------------------------------------------
# Rien n'est invente ici sur le format, la duree, le prix ni le statut
# d'organisme de formation : ces elements n'ont pas ete fournis. La page
# decrit ce que la formation couvre et ce qu'on sait faire a la fin, et
# renvoie vers un echange ou le format se definit. Aucune mention de
# Qualiopi ni de financement : ce serait une affirmation reglementee.
{
 'slug': 'formation-geo',
 'maj': '2026-12-22',
 'cible': {'mot': 'formation geo', 'volume': 390, 'kd': '0',
           'notes': 'formation referencement ia, formation seo ia'},
 'fil': 'Formation GEO',
 'titre': 'Formation GEO : rendre votre entreprise citable par les IA',
 'desc': 'Formation au référencement dans les IA génératives : comprendre '
         'comment un modèle choisit ses sources, produire du contenu citable '
         'et mesurer sa visibilité. Programme sur mesure.',
 'kick': 'Pour vos équipes',
 'h1': 'Former vos équipes au référencement dans les IA',
 'chapo': 'Le GEO n’est pas un outil à acheter, c’est une façon d’écrire, de '
          'structurer et de mesurer. Une équipe formée l’applique à chaque '
          'page qu’elle publie, sans prestataire.',
 'bouton': 'Parler de mon besoin',
 'prio': '0.8',
 'llms': 'Formation GEO : ce que couvre une formation au referencement dans '
         'les IA generatives, pour qui, et ce que les participants savent '
         'faire a la fin.',
 'service': 'Formation GEO',
 'blocs': [
   {'note': 'Définition',
    'h2': 'Qu’est-ce qu’une formation GEO ?',
    'tete': 'Une formation GEO apprend à une équipe à rendre son entreprise '
            'citable par les moteurs génératifs : comprendre comment un '
            'modèle sélectionne ses sources, écrire dans la forme qu’il '
            'extrait, et mesurer le résultat dans le temps.',
    'corps': [
      'Elle se distingue d’une formation au référencement classique sur un '
      'point : l’objectif n’est pas une position dans une liste de liens, '
      'mais une citation dans une réponse rédigée. Les fondamentaux '
      'techniques se recoupent, la façon d’écrire et de mesurer change.',
      'Elle s’adresse aux équipes qui publient déjà : marketing, '
      'communication, contenu. Pas besoin de savoir coder. Il faut en '
      'revanche avoir la main sur ce qui se publie, sans quoi la formation '
      'reste théorique.']},

   ENJEUX,

   {'note': 'Objectifs',
    'h2': 'Ce que vos équipes savent faire à la fin',
    'tete': 'Cinq capacités, vérifiables sur les pages qu’elles publient '
            'ensuite.',
    'pts': [
      '<b>Relever ce que les moteurs répondent.</b> Construire le corpus de '
      'questions d’achat de votre marché, interroger les moteurs, compter '
      'les citations. C’est la base de tout le reste.',
      '<b>Reconnaître une page citable.</b> Savoir dire, en lisant une page, '
      'si un modèle peut en extraire une réponse, et pourquoi pas le cas '
      'échéant.',
      '<b>Écrire pour l’extraction.</b> La question en titre, la réponse '
      'complète dans les deux phrases qui suivent, les entités nommées '
      'explicitement, des faits datés plutôt que des promesses.',
      '<b>Vérifier le socle technique.</b> Accès des robots des IA, données '
      'structurées cohérentes avec la page, fichier llms.txt, temps de '
      'réponse. Savoir repérer ce qui retire un site du jeu.',
      '<b>Identifier les sources tierces à travailler.</b> Comprendre où les '
      'modèles vont lire sur votre secteur, et ce qui s’y joue.']},

   {'note': 'Programme',
    'h2': 'Ce que couvre la formation',
    'tete': 'Quatre temps, dans cet ordre, parce que chacun conditionne le '
            'suivant.',
    'etapes': [
      {'t': 'Comment un moteur génératif choisit ses sources',
       'd': 'Le mécanisme de reformulation, de récupération et d’extraction. '
            'Sans ce modèle mental, le reste se retient par cœur au lieu de '
            'se comprendre.',
       'part': '100%'},
      {'t': 'Mesurer avant d’agir',
       'd': 'Construire le corpus de questions, relever les réponses, lire '
            'les résultats. Les participants repartent avec le relevé de '
            'leur propre marché.',
       'part': '78%', 'cle': True,
       'ici': 'Sur vos questions, pas sur un cas d’école'},
      {'t': 'Écrire et structurer',
       'd': 'La forme qu’un modèle extrait, appliquée à vos pages '
            'existantes. Atelier de réécriture sur votre contenu réel.',
       'part': '62%'},
      {'t': 'Tenir dans la durée',
       'd': 'Répéter la mesure, lire une évolution, arbitrer. Ce qui '
            'distingue une opération ponctuelle d’un travail continu.',
       'part': '40%'}],
    'fin': [
      'Le format, la durée et le nombre de participants se définissent avant, '
      'lors d’un échange. Une équipe de trois personnes qui publie un article '
      'par mois et une direction marketing de vingt personnes n’ont pas '
      'besoin de la même chose, et vendre le même programme aux deux serait '
      'malhonnête.']},

   {'note': 'Pour qui',
    'h2': 'À qui s’adresse cette formation',
    'tete': 'Aux équipes qui publient, et qui ont la main sur ce qui se '
            'publie.',
    'pts': [
      '<b>Équipes marketing et communication.</b> Celles qui produisent le '
      'contenu et décident de ce qui part en ligne.',
      '<b>Responsables SEO.</b> Qui maîtrisent déjà les fondamentaux et '
      'veulent la couche générative, sans repartir de zéro.',
      '<b>Dirigeants de petites structures.</b> Quand la personne qui décide '
      'est aussi celle qui écrit.'],
    'fin': [
      'Elle convient moins à une équipe qui externalise entièrement sa '
      'production de contenu : dans ce cas, c’est le prestataire qu’il faut '
      'former, ou l’accompagnement qu’il faut envisager.']},
 ],
 'faq': [
   ('Quelle est la durée de la formation ?',
    'Elle se définit avec vous. Le contenu couvre quatre temps, de la '
    'compréhension du mécanisme à la mesure continue, et leur profondeur '
    'dépend du niveau de départ de l’équipe et de ce qu’elle publie.'),
   ('Faut-il des connaissances techniques ?',
    'Non. Il faut savoir publier sur son site, pas savoir coder. Les points '
    'techniques abordés, comme l’accès des robots ou les données '
    'structurées, sont traités du point de vue de ce qu’il faut vérifier et '
    'demander, pas de la mise en œuvre.'),
   ('La formation se fait-elle sur notre propre contenu ?',
    'Oui, c’est le principe. Le relevé se fait sur les questions de votre '
    'marché et les ateliers de réécriture portent sur vos pages existantes. '
    'Un cas d’école ne produit aucun changement une fois la session finie.'),
   ('Quelle différence avec l’accompagnement GEO ?',
    'La formation rend votre équipe autonome ; l’accompagnement fait le '
    'travail avec vous dans la durée. Les deux se combinent souvent : former '
    'd’abord, puis accompagner sur les chantiers qui demandent du temps, '
    'comme les sources tierces.'),
 ],
 'voisins': voisins('audit-geo', 'agence-geo', 'referencement-ia'),
 'cend': {
   'h2': 'Parlons de ce que votre équipe doit savoir faire',
   'p': 'Un échange de trente minutes avec un consultant pour cadrer le '
        'besoin, le niveau de départ et le format. Sans engagement.',
   'bouton': 'Parler de mon besoin'},
},
]


# --------------------------------------------------------------------------
# Brochure commerciale
# --------------------------------------------------------------------------
# Document envoye par lien a un prospect, pas page de referencement. Elle
# est donc 'prive' : noindex, hors du plan du site et hors du llms.txt.
# Ce n'est pas un detail, c'est ce qui evite que Google serve a tout le
# monde un document destine a une personne.
#
# Les chiffres repris ici sont ceux du releve publie et de la fiche Google.
# Les avis sont recopies mot pour mot depuis ceux qui figurent deja sur la
# page d'accueil. Les logos sont des images sans nom dans le source.

PAGES += [
{
 'slug': 'brochure',
 'maj': '2026-12-22',
 'prive': True,
 'cible': {'mot': None, 'volume': 0, 'kd': 'n/a',
           'notes': 'document commercial envoye par lien : aucune cible, '
                    'et volontairement exclu du plan du site'},
 'fil': 'Brochure',
 'titre': 'NAZAR, référencement sur Google et sur les IA génératives',
 'desc': 'Présentation de NAZAR : ce que change la recherche par IA, ce que '
         'nous faisons, nos résultats et comment démarre un accompagnement.',
 'kick': 'Présentation',
 'h1': 'Vos prochains clients vous cherchent sur les IA',
 'chapo': 'NAZAR est un collectif de consultants en référencement. Nous '
          'relevons ce que les moteurs génératifs répondent sur votre '
          'marché, et nous faisons entrer votre nom dans la réponse.',
 'bouton': 'Réserver un audit gratuit',
 'prio': '0.0',
 'llms': '',
 'couverture': {
   'kick': 'Présentation',
   'pied': 'NAZAR · Collectif SEO et GEO · nazar-seo.fr'},
 'blocs': [
   {'note': 'Le constat',
    'h2': 'La recherche d’achat est en train de changer de porte d’entrée',
    'tete': 'Une part croissante des recherches d’achat commence désormais '
            'dans un assistant génératif plutôt que dans un moteur de '
            'recherche. Et un assistant ne propose pas dix résultats : il '
            'rédige une réponse et nomme deux ou trois acteurs.',
    'fin': [
      'Être absent de cette réponse, ce n’est pas être mal classé. C’est ne '
      'pas exister pour la personne qui pose la question. Il n’y a ni '
      'deuxième page, ni dixième place.']},

   ENJEUX,

   {'note': 'Notre métier',
    'h2': 'Ce que fait NAZAR concrètement',
    'tete': 'Cinq chantiers, dans cet ordre, parce que chacun conditionne le '
            'suivant.',
    'pts': [
      '<b>Cartographier les questions d’achat.</b> Pas des mots-clés, des '
      'questions. Celles que vos acheteurs posent réellement avant de vous '
      'contacter.',
      '<b>Rendre le site lisible par les modèles.</b> Structure des pages, '
      'données structurées, fichier llms.txt, accès des robots d’indexation '
      'des IA.',
      '<b>Produire le contenu qu’un modèle peut citer.</b> La réponse '
      'complète dès les premières phrases, les entités nommées '
      'explicitement, des faits vérifiables.',
      '<b>Travailler les sources tierces.</b> Un modèle ne cite pas que '
      'votre site : il reprend ce qui se dit de vous ailleurs. C’est le '
      'chantier le plus négligé, et souvent le plus déterminant.',
      '<b>Mesurer chaque semaine.</b> Même corpus de questions, même '
      'intervalle, pour que le progrès soit opposable et non ressenti.'],
    'photo': {'src': '/consultant-seo-nazar.jpg',
              'alt': 'Un consultant NAZAR au travail',
              'legende': 'Nos consultants interrogent les moteurs devant '
                         'vous, sur les questions de votre marché.'}},

   {'note': 'La preuve',
    'sombre': True,
    'h2': 'Nous mesurons, y compris quand le résultat nous dessert',
    'tete': 'Le 13 novembre 2026, nous avons posé six questions d’achat à '
            'quatre moteurs génératifs et compté les agences citées sur '
            'vingt-quatre réponses. Nous avons publié le relevé entier, '
            'méthode et limites comprises.',
    'corps': [
      'Dix-neuf domaines y figurent. NAZAR n’en fait pas partie, et nous '
      'l’écrivons sur notre propre site. Un classement dont l’auteur sort '
      'premier ne vaut rien, et nous demandons à nos clients d’accepter le '
      'même traitement : un relevé se lit tel qu’il sort.',
      'C’est exactement la mesure que nous appliquons à votre marché, et '
      'c’est ce qui distingue un accompagnement d’une promesse.']},

   {'note': 'Ils en parlent',
    'h2': 'Ce que disent nos clients',
    'tete': 'Avis publics, repris mot pour mot. Note de 4,9 sur 36 avis sur '
            'notre fiche Google.',
    'pts': [
      '<b>Keita Isaac, directeur commercial et marketing.</b> « Merci '
      'beaucoup à l’équipe de Nazar pour avoir apporté une assistance et un '
      'savoir-faire de pointe dans le cadre de l’intégration de notre '
      'nouvelle marque au catalogue, ainsi que pour la formation de nos '
      'équipes au référencement IA. »',
      '<b>Sylvain Paycieux, co-fondateur.</b> « Non seulement ils ont su '
      'optimiser la visibilité de notre site, mais ils ont aussi su '
      's’adapter à notre secteur pour créer du contenu qualitatif qui nous a '
      'permis de générer des leads qualifiés. »',
      '<b>Imane Aitbaady, head of marketing.</b> « Clément est disponible, '
      'clair dans ses explications et propose des actions concrètes adaptées '
      'à notre activité. Les backlinks proposés sont de bonne qualité et on '
      'commence à voir des résultats. »']},

   {'note': 'Références',
    'h2': 'Ils nous font confiance',
    'tete': 'NAZAR accompagne plus de 100 entreprises B2B dans leur '
            'positionnement sur Google et sur les principales IA.',
    'logos': ['ref-01.webp', 'ref-02.webp', 'ref-03.webp', 'ref-04.webp',
              'ref-08.webp', 'ref-09.webp', 'ref-10.webp', 'ref-13.webp']},

   {'note': 'Démarrer',
    'h2': 'Comment commence un accompagnement',
    'tete': 'Par un audit gratuit, en visioconférence, sans préparation de '
            'votre côté.',
    'ol': [
      'Vous choisissez un créneau. Le rendez-vous dure trente minutes, '
      'l’audit lui-même en prend neuf : le reste est là pour vos questions.',
      'Un consultant interroge les moteurs en direct, devant vous, sur les '
      'questions que posent vos acheteurs.',
      'Vous repartez avec le relevé, les concurrents cités nommément et une '
      'feuille de route. Sans engagement, et sans obligation de travailler '
      'avec NAZAR ensuite.'],
    'fin': [
      'Le périmètre d’un accompagnement se décide après cet audit, jamais '
      'avant : un marché où trois acteurs sont déjà cités partout ne demande '
      'pas le même travail qu’un marché où les modèles hésitent encore.']},
 ],
 'cend': {
   'h2': 'Voyons ce que les IA répondent sur votre marché',
   'p': 'contact@seo-nazar.fr · +33 7 43 39 25 74 · nazar-seo.fr',
   'bouton': 'Réserver un audit gratuit'},
},
]
