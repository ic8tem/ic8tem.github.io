[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · **Français** · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Réglages et dossier des données

## L'onglet Paramètres

L'onglet Paramètres regroupe le fonctionnement général du programme : Apparence (police, thème et langue), Mises à jour du programme (vérification sur GitHub au démarrage et toutes les 30 minutes, mises à jour automatiques et silencieuses, Vérifier maintenant), Sources en direct (mise à jour automatique toutes les 5 minutes), RMOB (observateur, téléchargement immédiat et prélèvement automatique) et Programme (lignes de commandes et dossier des données). Les paramètres du calcul restent dans les lignes de commandes au-dessus des onglets.

**Mode compact**: Le mode compact replie au démarrage les lignes de commandes, raccourcit la bande des horizons et masque les longues descriptions (elles restent dans les info-bulles) : utile sur les portables de 13-15 pouces.

## La barre des onglets

À l'extrémité droite de la barre des onglets, de droite à gauche :

| Commande | Rôle |
|---|---|
| **Langue** (liste) | Langue de l'interface ; voir [Langue](#langue) |
| **Commandes ▴ / ▾** | Replie ou déplie les deux rangées de commandes au-dessus des onglets ; voir [Police et Commandes](#police-et-commandes) |

Changer de langue ou de thème enregistre les réglages et **reconstruit la fenêtre** à la même position et à la même taille, sur le même onglet : inutile de redémarrer.

## Langue

36 langues d'interface, les mêmes que YAEC et E-LAYER ANALYZER (les termes communs avec YAEC sont traduits de la même façon) :

| Langue | Code | Fichier |
|---|---|---|
| Italiano | `it` | aucun : l'italien est la langue de base (les clés) |
| English | `en` | `data/lingue/en.txt` |
| Deutsch | `de` | `data/lingue/de.txt` |
| Français | `fr` | `data/lingue/fr.txt` |
| Español | `es` | `data/lingue/es.txt` |
| Português (Portugal) | `pt` | `data/lingue/pt.txt` |
| Português (Brasil) | `pt-br` | `data/lingue/pt-br.txt` |
| Nederlands | `nl` | `data/lingue/nl.txt` |
| Svenska | `sv` | `data/lingue/sv.txt` |
| Norsk (bokmål) | `nb` | `data/lingue/nb.txt` |
| Dansk | `da` | `data/lingue/da.txt` |
| Íslenska | `is` | `data/lingue/is.txt` |
| Eesti | `et` | `data/lingue/et.txt` |
| Latviešu | `lv` | `data/lingue/lv.txt` |
| Lietuvių | `lt` | `data/lingue/lt.txt` |
| Polski | `pl` | `data/lingue/pl.txt` |
| Čeština | `cs` | `data/lingue/cs.txt` |
| Magyar | `hu` | `data/lingue/hu.txt` |
| Română | `ro` | `data/lingue/ro.txt` |
| Ελληνικά | `el` | `data/lingue/el.txt` |
| Русский | `ru` | `data/lingue/ru.txt` |
| Українська | `uk` | `data/lingue/uk.txt` |
| Türkçe | `tr` | `data/lingue/tr.txt` |
| Afrikaans | `af` | `data/lingue/af.txt` |
| العربية | `ar` | `data/lingue/ar.txt` |
| עברית | `he` | `data/lingue/he.txt` |
| اردو | `ur` | `data/lingue/ur.txt` |
| हिन्दी | `hi` | `data/lingue/hi.txt` |
| বাংলা | `bn` | `data/lingue/bn.txt` |
| ไทย | `th` | `data/lingue/th.txt` |
| Bahasa Indonesia | `id` | `data/lingue/id.txt` |
| Tagalog | `tl` | `data/lingue/tl.txt` |
| 中文 (简体) | `zh` | `data/lingue/zh.txt` |
| 中文 (繁體) | `zh-tw` | `data/lingue/zh-tw.txt` |
| 日本語 | `ja` | `data/lingue/ja.txt` |
| 한국어 | `ko` | `data/lingue/ko.txt` |

Au premier démarrage, YA-MS utilise la **langue du système** si c'est l'une d'elles, sinon l'italien. Les nombres et les dates suivent la langue choisie (par ex. point décimal en anglais, virgule en italien et en allemand). Tout texte absent d'un fichier de traduction s'affiche en italien. Sous Linux, le chinois, le japonais, le coréen, l'arabe, l'hébreu, l'ourdou, le hindi et le bengali nécessitent des polices adaptées (par ex. les familles Noto) : voir [Dépannage](Troubleshooting-FAQ-fr#sous-linux-le-texte-japonais-saffiche-en-carrés).

Le document [Explication du calcul de l'efficacité](Efficiency-Explanation-fr) suit la langue de l'interface ; le manuel de calcul se trouve dans `doc/` (italien) et `doc/manuali/` (les 35 autres langues).

## Schémas de couleurs

La liste **Thème** propose 12 schémas, les mêmes que ceux du programme EME de l'auteur, YAEC, plus la palette d'origine de YA-MS :

| Schéma | Description |
|---|---|
| **Clair** | par défaut |
| **Nuit** | tons bleu foncé, pour l'usage de nuit |
| **Noir** | fond noir, pour l'obscurité et les écrans OLED |
| Pastel bleu clair · Pastel orange · Pastel aigue-marine · Pastel vert · Pastel rose · Pastel lilas · Pastel indigo · Pastel marron | huit schémas pastel clairs |
| **Traînée météorique** | le style d'origine de YA-MS (jusqu'à la version 1.2.0) : violet nuit avec bleu clair, violet, vert clair, jaune et orange |

Le schéma s'applique à tous les onglets et est enregistré dans `config.ini` (clé `tema`).

## Police et Commandes

- **Police** (Paramètres) : agrandit **tout le texte** de **85 à 140 %** par pas de 5 % ; les traits, les cercles et les cartes gardent leur taille. Avec de grandes polices, les onglets passent sur une deuxième ligne et les cartes de synthèse s'agrandissent.
- **Commandes** : avec de grandes polices ou un petit écran, repliez les deux rangées de commandes pour laisser de la place aux cartes et aux graphiques. L'état est mémorisé.

## Dossier des données

Toutes les données et tous les réglages se trouvent dans un seul dossier **`data`** **à côté du programme** – pas d'AppData, pas de dossiers système :

| Système | Programme | Données |
|---|---|---|
| Windows (installeur) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (portable) | là où vous l'avez décompressé | `data` à côté de `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Au démarrage, le programme crée le dossier si nécessaire et ne copie que les fichiers de départ **manquants** : les fichiers que vous avez modifiés ne sont jamais écrasés. Les fichiers de traduction de `data/lingue` sont des fichiers du programme et sont remplacés quand ceux de la nouvelle version sont plus récents.

### Fichiers modifiables

| Fichier | Contenu |
|---|---|
| `sciami.csv` | Catalogue des essaims (valeurs IMO et valeurs de travail) ; voir [Essaims](Showers-fr#modifier-le-catalogue) |
| `massimi_imo.csv` | Dates et heures des maxima publiées par l'IMO (2026, 2027) : **ajoutez ici les nouvelles années** |
| `ant_radiante.csv` | Position de la Source de l'antihélion (tableau 6 de l'IMO) |
| `fonti_radar.csv` | Adresses des radars ; `attivo=1` télécharge, `0` ignore |
| `regole_sperimentali.csv` | Constantes et règles utilisées, chacune avec sa source (référence) |
| `lingue/<code>.txt` | Traductions de l'interface ; voir [Contribuer](Contributing-and-Contacts-fr#traductions) |
| `config.ini` | Réglages (voir plus bas) |

### Fichiers créés par le programme

| Fichier / dossier | Contenu |
|---|---|
| `config.ini` | Réglages |
| `flusso_collm.csv` | Archive horaire du flux de Collm |
| `quote_collm.csv` | Archive des altitudes des traînées |
| `radar/` | Dernières images radar et fichiers RMOB |
| `mappa/` | Côtes et frontières Natural Earth (téléchargées au premier démarrage) |
| `adif_quadrati.csv` | Carrés du dernier ADIF chargé |
| `efficienza_spiegazione.txt`, `.docx` | Le [document d'explication](Efficiency-Explanation-fr) |
| `backup/` | Copies des fichiers du programme remplacés par une mise à jour (un dossier par version) |
| `aggiornamento/` | Paquet téléchargé pendant une mise à jour (supprimé au démarrage suivant) |

## config.ini

Texte brut, une ligne `clé=valeur` par réglage (les lignes commençant par `#` ou `;` sont des commentaires). Le programme l'écrit à la fermeture : **modifiez-le donc avec YA-MS fermé**. Les clés qu'il peut être utile de connaître :

| Clé | Par défaut | Signification |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | Votre locator et votre altitude (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Locator et altitude du correspondant (m) |
| `banda_MHz` | 144 | Bande (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Altitude des traînées (km) ; 1 = utiliser le mode de Collm |
| `elevazione_lobo_gradi` | 0 | Élévation du lobe (°) |
| `boom_m` | 4.6 | Longueur du boom de la Yagi (m) |
| `hot_spot_km` | 150 | Distance de Hot A / Hot B au point milieu (30–400 km) |
| `lingua` | système / `it` | Code de langue (l'un des 36 codes ci-dessus, par ex. `it`, `en`, `de`) |
| `tema` | `chiaro` | Schéma de couleurs : `chiaro` (Clair), `scuro` (Nuit), `nero` (Noir), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Traînée météorique) |
| `carattere_pct` | 100 | Taille de police (85–140 %) |
| `comandi_visibili` | 1 | 1 = rangées de commandes affichées, 0 = repliées |
| `mostra_mappa`, `vista_alto` | 1, 1 | Carte d'Europe, vue de dessus dans la voûte céleste |
| `aggiornamento_automatico` | 1 | Vérification automatique des sources toutes les 5 minutes |
| `esponente_lambda` | 3 | Exposant λ dans l'onglet Flux radar |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Données du bilan de liaison |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Prévision expérimentale : fréquence, k, K |
| `rmob_osservatore` | vide | Nom de l'observateur RMOB |
| `rmob_automatico` | 0 | Téléchargement RMOB automatique (à activer seulement avec l'autorisation de RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Modèle d'adresse RMOB |
| `graves_sequenza` | 0 | Séquence du faisceau GRAVES : 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Recherche de nouvelles versions sur GitHub au démarrage (une fois par jour) ; 0 = non |
| `aggiornamenti_salta` | vide | Version pour laquelle vous avez choisi *Ignorer cette version* |

## Confidentialité

YA-MS ne collecte aucune donnée et n'affiche aucune publicité. Il ne se connecte à internet que pour télécharger des données publiques : les images des radars de Collm et de Sodankylä, la carte Natural Earth (premier démarrage) et, si vous le demandez, un fichier RMOB.
