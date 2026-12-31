# Nouveautés de la 0.6 (0.6.0 – 0.6.5)

Les 0.6.x sont des **pré-versions** : on les télécharge depuis la [page des versions](https://github.com/ic8tem/IP-TRX-CTRL/releases), mais la mise à jour automatique ne les installe pas tant qu'elles ne deviennent pas des versions normales. Le protocole reste le 3 : elles fonctionnent avec les 0.3.x, 0.4.x et 0.5.x.

## Langues (0.6.0, 0.6.1)

L'interface est en **38 langues**, slovène compris ; on la choisit dans les Réglages. Merci à KR4RLU Robert pour la relecture de l'anglais.

## Concours depuis le client avec N1MM+ (0.6.0)

- **CAT Kenwood pour les logiciels de log.** Le client montre un poste Kenwood (TS-2000, TS-480 ou TS-590SG) sur un port virtuel (com0com sous Windows, « virtuel » sous Linux et Mac).
  - Fréquence, mode, split, PTT et CW vont au poste distant.
  - Le changement de VFO est refusé pendant l'émission.
- **WinKeyer émulé.** La CW de N1MM+, DXLog ou Win-Test sort du poste distant.
- S55OO Goran l'a essayé : cela fonctionne.

## Large bande facultative, QSO dans QLog (0.6.0)

- Avec une liaison stable, le panadapter arrive aussi ; sur une ligne instable, il ne reste que les commandes et l'audio dans le casque.
- Chaque QSO peut aller directement dans `qlog.db`.

## Boîte d'accord et filtre (0.6.3, 0.6.4)

- **ATU**, **TUNE** (avec les mêmes règles que le PTT) et **FIL** (filtre de 50 Hz à 9 kHz).
- Depuis la 0.6.4, l'accord ne bloque plus l'émission distante et ne déclenche plus la protection ROS.
- Essayé avec un IC-7600.

## Rotors d'antenne de la station distante (0.6.5)

IP-TRX-CTRL parle au logiciel du rotor sur le PC du poste (**YA-ROT**, PstRotator, Node-RED…), qui garde les secteurs interdits et l'arrêt de sécurité.

**Sur le serveur**, jusqu'à 4 rotors, un par ligne, au format `nom; type; hôte:port; décalage; couleur` :
- `rotctld` : YA-ROT serveur (4533, 4534, 4535, 4536) ou rotctld de Hamlib ;
- `pst` : UDP compatible PstRotator.

**Sur le client :**
- **Onglet « Rotors »**, avec « Tourner » et « STOP » pour chaque rotor et « Tourner tous ».
- **Émulation PstRotator** (UDP 12000/12001) et **N1MM** (UDP 12040), pour que N1MM+, YA-CONTEST ou Win-Test tournent l'antenne distante.

Remerciements : IV3FSG Elvira, KR4RLU Robert, S55OO Goran.
