"""Les familles des huit arrière-arrière-grands-mères de Camille. donnees.py en fait donnees/alliees.json.
id = adresse sans accent ; qui, mari = codes de data.py ; f = famille du mari (couleur) ; img = acte où le nom est écrit, zone = le nom, en pixels de l'image ;
q = une ligne sur la carte ; qui_sont = réponse à « Qui sont-ils ? » ; faits = [titre, texte] ; doutes = ce qui manque.
Telle : texte seulement, jamais d'image des archives de la Somme."""
ALLIEES=[
dict(id='Dagois',zone=(405, 695, 560, 765),n='Dagois',qui='dagois',mari='louisa',f='Auvity',img='dagois-duplaix-1812',
 q='Des tisserands et des laboureurs de Préveranges, dans le Cher.',
 qui_sont='Catherine Dagois est la mère des six frères Auvity partis en 1914. Elle a épousé Louis Auvity en 1881. Sa famille vit à Préveranges et dans les villages voisins très probablement depuis le règne de Louis XIV.',
 faits=[['Le métier à tisser','Charles Dagois est tisserand, comme ses frères Jean et Pierre. Son fils Jean l’est aussi. Avant eux, Denis était charpentier et Michel laboureur.'],
  ['Deux cousins sans le savoir ?','Charles Dagois et Catherine Duplaix, mariés en 1812, ont une ancêtre commune : Martine Julien. Veuve en 1733, elle s’est remariée l’année suivante. Charles descend du premier mari, Catherine du second.'],
  ['Mariée à 16 ans','Catherine Duplaix a 16 ans le jour de ses noces. Elle n’a pas connu son père, mort quand elle avait onze mois.']],
 doutes='Les plus anciens, avant 1730, viennent surtout de relevés faits par des bénévoles. Les registres eux-mêmes restent à lire : ces personnes sont marquées « Très probable ».'),
dict(id='Geoffroy',zone=(2190, 303, 2325, 362),n='Geoffroy',qui='zelie',mari='pierref68',f='Floquet',img='geoffroy-berthomier-1873',
 q='Des maçons de Clugnat, dans la Creuse.',
 qui_sont='Zélie Geoffroy est la mère d’Ernestine Floquet, l’arrière-grand-mère de Camille. Elle a épousé Pierre Floquet en 1890. Ses parents et ses grands-parents viennent de deux hameaux de Clugnat : La Faye-Chapon et Les Courtiaux.',
 faits=[['Des maçons de père en fils','Pierre Geoffroy est maçon, son fils Charles et son petit-fils Étienne aussi. Les maçons de la Creuse partaient travailler loin. Pierre est mort en 1816 à Saulzais-le-Potier, dans le Cher, quand Charles avait un an et demi.'],
  ['Deux Berthomier se marient','En 1848, Sébastien Berthomier épouse Léonarde Berthomier. Ils sont cousins germains : leurs pères sont frères. Léonarde a 16 ans.'],
  ['Un nom de famille rare','Une ancêtre de Zélie s’appelait Marie Aujourd’hui. Elle est morte à Rimondeix en 1806.']],
 doutes='Tous les parents trouvés jusqu’ici sont prouvés par un acte. Les générations d’avant restent à chercher.'),
dict(id='Jannot',zone=(1040, 975, 1205, 1050),n='Jannot',qui='jannot',mari='jacquesb',f='Beaujard',img='jannot-thomas-1825',
 q='Des paysans de Nouzerines. L’un d’eux n’est jamais revenu de la guerre.',
 qui_sont='Marie Honorine Jannot est la mère de Justin Beaujard, l’arrière-grand-père de Camille. Elle a épousé Jacques Beaujard en 1899. Sa famille cultive la terre à Nouzerines, dans la Creuse.',
 faits=[['Marien, le soldat disparu','Marien Jannot part à l’armée avant 1804. Sa femme, Louise Gendreau, reste seule avec leur fils Étienne. En 1825, quand Étienne se marie, on n’a « jamais reçu de nouvelles » de son père.'],
  ['Deux mariages en une heure','Le 29 janvier 1793, à Nouzerines, Pierre Jannot épouse une Thomas à dix heures. À onze heures, sa sœur Jeanne épouse un autre Thomas, Antoine. Jeanne et Antoine sont des ancêtres de Camille.'],
  ['Un couvreur','Du côté de sa mère, Marie Honorine descend de Silvain Aussanaire, couvreur à Bétête.']],
 doutes='Le mariage de Marien et de Louise n’a pas été retrouvé. On cherche aussi le régiment de Marien.'),
dict(id='Guillot',zone=(20, 1030, 175, 1100),n='Guillot',qui='guillot',mari='jeanr',f='Rapinat',img='guillot-desjobert-1826',
 q='Des ouvriers de ferme et des maçons de Saint-Dizier-les-Domaines.',
 qui_sont='Anne Guillot est la mère d’Yvonne Rapinat, l’arrière-grand-mère de Camille. Elle a épousé Jean Rapinat en 1878. Sa famille vit à Saint-Dizier-les-Domaines, dans la Creuse.',
 faits=[['Du domestique au maçon','Louis Guillot est domestique à Châtelus quand il se marie, en 1826. Son fils Pierre devient maçon. Il meurt en 1870 à Tantonville, près de Nancy, loin de chez lui.'],
  ['Anne Mazurier, née sans père connu','La mère d’Anne Guillot est née en 1828 à Puymaury. L’acte dit « enfant naturelle » et « père inconnu ». Un maçon du village, Jean-Baptiste Mazurier, est venu la déclarer.'],
  ['Le mauvais nom','À son mariage, Jeanne Desjobert est appelée Maldant : l’adjoint au maire a écrit le nom de sa mère à la place du sien.']],
 doutes='On ne saura sans doute jamais qui était le père d’Anne Mazurier. Les parents de sa mère, Marie, restent à trouver.'),
dict(id='Pourchy',zone=(2235, 440, 2350, 490),n='Pourchy',qui='pourchy',mari='jules',f='Velay',img='pourchy-pinet-1832',
 q='Des paysans d’Agnielles, un village de montagne des Hautes-Alpes.',
 qui_sont='Marie Joséphine Pourchy est la mère d’Auguste Velay, l’arrière-grand-père de Camille. Elle a épousé Jules Velay en 1896. Son père, Jean Auguste, a quitté la montagne pour travailler au chemin de fer.',
 faits=[['Trouvés grâce à un recensement','On ne savait pas d’où venaient les Pourchy. En 1911, à Avignon, l’agent du recensement a noté le lieu de naissance de Jean Auguste : Agnielles. Les registres du village ont donné la suite.'],
  ['Un paysan qui sait écrire','En 1832, Pierre Michel Pourchy signe son acte de mariage : « pourchi ». Son père et sa femme, eux, ne savent pas écrire.'],
  ['Concierges à Avignon','En 1911, Jean Auguste a 70 ans. Il est concierge avec sa femme, Thercide Angélique Uzet.']],
 doutes='Le mariage de Jean Auguste et de Thercide Angélique Uzet n’a pas été trouvé. Les parents d’Angélique sont donc encore inconnus.'),
dict(id='Aime',zone=(355, 735, 500, 800),n='Aimé',qui='aime',mari='marius',f='Volle',img='aime-chambonnet-1841',
 q='Des paysans des hameaux perchés de l’Ardèche.',
 qui_sont='Julie Aimé est la mère d’Élise Volle, l’arrière-grand-mère de Camille. Elle a épousé Marius Volle en 1898. Sa famille vit dans la montagne ardéchoise, entre Saint-Genest-Lachamp, Gluiras, Marcols et Mézilhac.',
 faits=[['Mariés entre voisins','En 1841, Jean Pierre Aimé épouse Jeanne Chambonnet. Les deux familles habitent le même hameau, Magnanoux.'],
  ['Tous des Jean Pierre','Le père d’Henri Aimé s’appelle Jean Pierre. Ses deux grands-pères aussi. Pour s’y retrouver, le maire écrit « autre Jean Pierre ».'],
  ['Henriette, dite Victoire','La grand-mère maternelle de Julie s’appelle Henriette Chaussabel quand elle se marie, en 1856, et Victoire vingt ans plus tard. Sa fille est née quatre mois après la noce.']],
 doutes='Tous les parents trouvés sont prouvés par un acte. Quelques noms de hameaux restent difficiles à lire.'),
dict(id='Lhermitte',zone=(1260, 1540, 1525, 1630),n='Lhermitte',qui='lhermitte',mari='louisl',f='Lepreux',img='lhermitte-prevost-1864',
 q='Des ouvriers des champs de Sommelans et de Vichel, dans l’Aisne.',
 qui_sont='Angèle Lhermitte est la mère de Maurice, l’arrière-grand-père de Camille. Elle a épousé Louis Lepreux en 1908. Ses parents et ses grands-parents travaillaient dans les fermes, au sud de l’Aisne.',
 faits=[['Des registres sauvés deux fois','Les registres de Sommelans ont été détruits pendant la guerre de 14-18. Ils ont été recopiés en 1930. Sans ces copies, la famille s’arrêterait là.'],
  ['Remarié en deux mois','Pierre Théodore Prévost perd sa première femme le 29 juillet 1836. Le 28 septembre, il épouse Anastasie Lefèvre.'],
  ['Anastasie, morte loin de chez elle','Anastasie meurt en janvier 1862 à Clermont, dans l’Oise. L’acte ne dit pas ce qu’elle y faisait.']],
 doutes='Le mariage de Victor Bonaventure Lhermitte et de Françoise Dugué, vers 1828, n’a pas été trouvé.'),
dict(id='Telle',zone=(1003, 1160, 1125, 1222),n='Telle',qui='telle',mari='georges',f='Desjardins',img='desjardins-telle-1909',
 q='Des marchands de fil et des journaliers de Fins, dans la Somme.',
 qui_sont='Marie Philomène Telle est la mère d’Yvette Desjardins, l’arrière-grand-mère de Camille. Elle a épousé Georges Desjardins en 1909 et a vécu jusqu’à 105 ans. Elle est née à Ham en 1887 et porte le nom de sa mère : l’acte ne nomme pas son père. La famille vient de Fins, un village de la Somme.',
 faits=[['Un homme de presque 89 ans','François Telle naît à Fins en février 1737 et y meurt en janvier 1826. Il a connu Louis XV, la Révolution, Napoléon et le retour des rois.'],
  ['Marchand de fil','François est marchand « filatier » : il vend du fil. Son fils Pierre François devient journalier, puis son petit-fils part à Saint-Quentin.'],
  ['Des meuniers ?','La femme de Martin Telle, Marianne Barlemont, est très probablement la fille du meunier de Fins. Il a signé à son mariage, en 1736, mais l’acte ne dit pas qu’il est son père.']],
 doutes='La mère de Marie Philomène avait une sœur presque du même nom, et les actes ne donnent pas toujours le même âge. Elles ont les mêmes parents : la suite de l’arbre ne change pas. Les actes de la Somme ne sont pas montrés ici, car ces archives ne permettent pas de publier leurs images.')]
def alliees(SL,SRC):
    from PIL import Image
    o=[]
    for a in ALLIEES:
        b=dict(a,qui=SL[a['qui']],mari=SL[a['mari']]);im=Image.open(f"{SRC}images/{a['img']}.jpg").convert('RGB').crop(b.pop('zone'))
        im.resize((round(im.width*220/im.height),220),3).save(f"{SRC}images/noms/famille-{a['id']}.jpg",quality=86);o.append(b)
    return o
