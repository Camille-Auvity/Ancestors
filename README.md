# Les murmures du passé

Site de famille statique : arbre, familles, carte, histoires, photos, actes transcrits.

- `source/` : le site. Aucun outil à installer. Pour l'ouvrir chez soi : `cd source && python3 -m http.server`, puis http://localhost:8000.
- `outils/construire.py` : fabrique les actes (images, transcriptions, zones surlignées). Les actes des familles des épouses sont dans `outils/epouses.py`. Les pages des huit familles d’épouses (Dagois, Geoffroy, Jannot, Guillot, Pourchy, Aimé, Lhermitte, Telle) sont écrites dans `outils/alliees.py`.
- `outils/donnees.py` : fabrique l'arbre, la carte, les histoires et les photos.
- `outils/histoires.py` : textes des histoires et légendes des photos.
- `outils/pieces.py` : documents surlignés et transcrits montrés dans les histoires.
- `outils/voyage.py` : carte du voyage d'Antoine Rapinat.

Règle : une personne vivante n'apparaît que par son prénom et son lien de parenté. `donnees.py` s'arrête si une donnée passe.

Avant toute mise en ligne publique : recadrer les pages dont les marges parlent d'autres personnes, et régler les droits des images (Isère, Nord, Mémoire des hommes).

Les scripts de `outils/` lisent aussi l'arbre Excel, la carte et les scans d'origine, qui ne sont pas dans ce repo : ils ne tournent pas seuls. Le site, lui, est complet dans `source/`.
