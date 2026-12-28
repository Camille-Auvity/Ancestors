"""Acte du site -> personnes de l'arbre qu'il concerne directement."""
ACTES={l.split(':')[0]:l.split(':')[1] for l in '''floquet-blondet-1707:jeanf82 silvainf desbordesm
floquet-laville-1718:jeanf82
floquet-devenat-1730:jeanf82 devenat
francois-1736:francoisf jeanf82 devenat
jean-1758:jeanf82 claudef
floquet-savignat-1768:francoisf savignat lsavignat amicheau
michel-1775:michelf75 francoisf savignat
floquet-chaumillat-1802:michelf75 chaumillat
jean-1813:jeanf13 michelf75 chaumillat
floquet-furet-1840:jeanf13 furet jeanfu brody
floquet-pierre-1841:pierref41 jeanf13 furet nicolasf
floquet-dumery-1868:pierref41 dumery jdumery trompat
floquet-pierre-1868:pierref68 pierref41 dumery
floquet-geoffroy-1890:pierref68 zelie etgeoffroy berthomier
ernestine-1900:ernestine pierref68 zelie
beaujard-gendraud-1692:martin gendraud gabrielboiat
jean-1700:jeanb martin gendraud
beaujard-merot-1720:jeanb merot
rene-1734:rene jeanb merot
martin-1745:martin
beaujard-butte-1753:rene butte etienneb30
beaujard-dussous-1776:etienneb dussous jdussous rapin
gabriel-1794:gabrielb etienneb dussous
rene-1800:rene
beaujard-bourdeau-1814:gabrielb bourdeau jbourdeau lacore marieb99
etienne-1816:etienneb etienneb82
antoine-1822:antoineb gabrielb bourdeau
beaujard-ladet-1850:antoineb ladet bladet bord etienneb33
silvain-1854:silvainb antoineb ladet
beaujard-cholin-1876:silvainb cholin pcholin desbordesp
jacques-1877:jacquesb silvainb cholin
gabriel-1878:gabrielb
silvain-1885:silvainb jeanb84
beaujard-jannot-1899:jacquesb jannot bjannot aussanaire
justin-1900:justin jacquesb jannot
rapinat-gouyet-1785:leonardr64 gouyet leonardr jgouyet mlecocq
pierre-rapinat-1786:pierrer86 leonardr64 gouyet capton
leonard-rapinat-1792:leonardr64
rapinat-guitard-1825:pierrer86 guitard pguitard simonet
silvestre-1826:silvestre pierrer86 guitard
pierre-rapinat-1838:pierrer86
rapinat-megret-1848:silvestre megret smegret lauzanne
jean-rapinat-1854:jeanr silvestre megret
rapinat-guillot-1878:jeanr guillot pguillot mazurier
yvonne-1906:yvonne jeanr guillot celiner
auvity-joanny-1734:pierrea joanny gilberta72 meardon
gilbert-auvity-1736:gilberta72
auvity-perrot-1744:pierrea perrot
gilbert-auvity-1760:gilberta60 pierrea perrot
auvity-lorcerie-1763:francoisa46 lorcerie pierrea perrot
pierre-auvity-1767:pierrea
leonard-auvity-1799:leonarda gilberta60
auvity-pasquet-1809:gilberta60 pasquet
auvity-amichaut-1814:denis amichaux gilberta60 martinat gilberta68
gabriel-auvity-1827:gabriela denis amichaux
denis-auvity-1837:denis amichaux
auvity-cotineau-1851:gabriela cotineau vcotineau touzet
louis-auvity-1857:louisa gabriela cotineau
auvity-dagois-1881:louisa dagois jdagois rupon
victor-1893:victor louisa dagois
gabriel-auvity-1895:gabriela francoisa68
auvity-floquet-1920:victor ernestine
volle-chabrial-1777:jacquesvo2 jacquesvo
francoise-1778:francoisevo jacquesvo chambonnet
pierre-volle-1831:pierrev jacquesvo chambonnet
jeanne-michel-1832:michel jacquesmi jeannevo
volle-sanial-1836:andrev08 sanial jsanial armandon pierrev michel
andre-volle-1848:andrev48 andrev08 sanial
volle-beydon-1873:andrev48 beydon jbeydon vallete
marius-volle-1875:marius andrev48 beydon
andre-volle-1893:andrev08
volle-aime-1898:marius aime haime monteil jmonteil
elise-volle-1904:elisev marius aime
marguerite-vellet-1722:margueritev louisv coche
vellay-rossillion-1738:claudevel rossillion louisv coche
jacques-vellein-1745:jacquesv claudevel rossillion
antoine-vellein-1780:antoinev jacquesv berbiguier
vellein-gazet-1797:antoinev gazet mgazet deloye
esprit-vellein-1801:esprit antoinev gazet
esprite-berbiguier-1817:berbiguier jacquesv
jacques-vellein-1823:jacquesv
vellein-saumade-1823:esprit esaumade jsaumade rouvier
antoine-roch-velay-1827:roch esprit esaumade
antoine-vellein-1860:antoinev coste
esprit-vellein-1860:esprit
velay-buisson-1864:roch rosalie cbuisson ssaumade
jules-velay-1869:jules roch rosalie
antoine-roch-velay-1888:roch
velay-pourchy-1896:jules pourchy jpourchy uzet
auguste-velay-1898:auguste jules pourchy
firmin-lepreux-1830:firmin michell fallet
recensement-lepreux-1836:michell fallet eleonore victoirel firmin francoisvic
michel-lepreux-1849:michell francoisl guidet
lepreux-lepreux-1852:firmin zoe protais leclert michell fallet
joseph-lepreux-1856:josephl firmin zoe protais
lepreux-crouzet-1882:josephl crouzet lcrouzet kunglas
louis-lepreux-1884:louisl josephl crouzet
firmin-lepreux-1899:firmin
recensement-lepreux-1921:louisl lhermitte germainel
jean-baptiste-desjardins-1739:jb1739 jfdesj mmneve
desjardins-avet-1762:jb1739 avet jfdesj mmneve
albert-desjardins-1764:albert jb1739 avet
desjardins-francois-1787:albert francoisej ambroise dupas
desjardins-neve-1812:jb1792 neve mneve barbotin jacquesalb
jean-baptiste-desjardins-1813:jb1813 jb1792 neve
theophile-desjardins-1844:theophile jb1813 caplier
albert-desjardins-1845:albert jacquesalb
jean-baptiste-desjardins-1868:jb1792 louisd
desjardins-leblanc-1871:theophile leblanc vleblanc simon armand pierrejd
georges-desjardins-1886:georges theophile leblanc
jean-baptiste-desjardins-1890:jb1813 pierrejd alfredd
desjardins-telle-1909:georges telle mltelle marcellet laured
yvette-desjardins-1923:yvette georges telle
dagois-rupon-1839:jdagois rupon cdagois cduplaix mrupon mretat
marie-rupon-1873:rupon mrupon mretat jdagois
geoffroy-berthomier-1873:etgeoffroy berthomier cgeoffroy jdemaison sberth lberth
guillot-mazurier-1851:pguillot mazurier lguillot jdesjobert mmazurier
jannot-aussanaire-1864:bjannot aussanaire ejannot mthomas saussan edarquet
aime-monteil-1877:haime monteil jpaime jchamb jmonteil vchaurs
julie-aime-1878:aime haime monteil
marie-josephine-pourchy-1875:pourchy jpourchy uzet
angele-lhermitte-1886:lhermitte evlher aprevost
marie-louise-philomene-1846:mltelle mlthib
telle-thibauville-1846:pftelle mlthib pftelle0 pcaze ftelle gsolem fcaze mmrobert pfthib maherb
dagois-duplaix-1812:cdagois cduplaix midagois fthomas jduplaix amoutat
berthomier-berthomier-1848:sberth lberth clberth abrunet jberth94 gvernaudon
jannot-thomas-1825:ejannot mthomas majannot lgendreau anthomas jejannot
guillot-desjobert-1826:lguillot jdesjobert siguillot mlacoste sidesjobert jmaldant
aime-chambonnet-1841:jpaime jchamb jpaime0 jberthiaud jpchamb scollange
pourchy-pinet-1832:pmpourchy mpinet jopourchy faubepin japinet mbonnet
lhermitte-prevost-1864:evlher aprevost vblher ffdugue ptprevost alefevre jlprevost mmbricoteau anlefevre magadiot'''.split('\n')}
