---
title: "CRA et Beckhoff : suivre les failles TwinCAT"
description: >-
  Programmeur d'automates chez un constructeur de machines : ce que le CRA impose
  quand vous intégrez du Beckhoff, et comment suivre les avis TwinCAT via CERT@VDE
  et CSAF, avec un script Python.
---

# Beckhoff corrige TwinCAT, pas vos machines : suivez les avis de vos fournisseurs

> **CRA & Dev #10** · [Série « CRA & Dev »](index.md) · Lecture : environ 7 min · Automatisme, Python ·
> Exemple : [`examples/10-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff)

## Ce que demande le CRA

Vous programmez les automates d'un constructeur de machines spéciales. Dans
l'armoire : un PC industriel Beckhoff, TwinCAT, un serveur HMI, un routeur de
télémaintenance. Un jour, Beckhoff publie un avis de sécurité sur TwinCAT, et la même
question tombe au bureau d'études comme au SAV : c'est à Beckhoff de s'en occuper,
ou à nous ?

Pour le [Cyber Resilience Act][cra], c'est à votre entreprise. Une machine vendue
dans l'UE est concernée dès que son PC ou son automate peut être relié, directement
ou non, à un réseau ou à un autre appareil : le réseau de l'usine, une supervision,
un routeur de télémaintenance, mais aussi le PC de programmation branché le temps
d'une intervention (article 2, paragraphe 1). Vous la vendez sous votre nom : vous
en êtes le fabricant, composants achetés compris (article 3, point 13). Le règlement
vous demande de :

- **vérifier ce que vous intégrez** : un composant acheté ne doit pas affaiblir la
  sécurité de la machine (article 13, paragraphe 5) ;
- **suivre et traiter les failles de toute la machine**, TwinCAT compris
  (article 13, paragraphe 8), et garder une trace écrite de ce que vous décidez
  (paragraphe 7) ;
- **prévenir le fournisseur** si vous trouvez vous-même une faille dans son
  composant, et la traiter sur votre machine : une mesure d'attente, puis son
  correctif (article 13, paragraphe 6) ;
- **assurer ce suivi pendant une période d'assistance** de cinq ans au minimum
  (article 13, paragraphe 8) ;
- **notifier une faille activement exploitée ou un incident grave** : alerte
  précoce sous 24 heures, notification sous 72 heures, puis rapport final, et
  informer les clients touchés (article 14, paragraphes 1 à 4 et 8).

La notification se fait sur la plateforme unique de signalement de l'ENISA, l'agence
européenne de cybersécurité. Elle la transmet au centre national de réponse aux
incidents (CSIRT) : en France, le CERT-FR de l'ANSSI ([FAQ de l'ANSSI][anssi]). Un
constructeur établi hors de l'UE se rattache au pays de son mandataire, sinon de son
importateur (article 14, paragraphe 7). Inscrivez-vous avant d'en avoir besoin.

Pour les machines mises sur le marché avant le 11 décembre 2027, seule la
notification s'applique, depuis le 11 septembre 2026. Le reste vaut pour les
machines livrées ensuite, ou modifiées substantiellement : un rétrofit qui change la
sécurité de la machine ou son usage prévu en fait partie (article 69, paragraphes 2
et 3 ; article 3, point 30). L'inventaire, lui, sert dès maintenant : sans lui,
impossible de dire en 24 heures si une faille exploitée touche vos machines.

![Cas 1, Beckhoff publie un avis : Beckhoff corrige et publie, CERT@VDE diffuse, vous vérifiez chaque machine, décidez et notez, puis vous livrez le correctif ou une mesure d'attente à vos clients, installé à l'arrêt planifié ; si la faille est exploitée sur vos machines, vous alertez les autorités sous 24 heures et informez les clients touchés. Cas 2, vous trouvez la faille : vous prévenez Beckhoff dans tous les cas et, si la faille est exploitée, vous alertez les autorités sous 24 heures et informez les clients touchés.](images/beckhoff-qui-fait-quoi.svg)

Si l'avis de Beckhoff porte sur une faille activement exploitée, et qu'elle est
exploitable sur vos machines, vous la notifiez vous aussi : Beckhoff notifie pour
son composant, vous pour votre machine. Si elle n'est pas exploitable sur vos
machines, vous n'avez pas à la notifier (article 14, paragraphe 1 ;
[FAQ de la Commission][faq]).

## Le piège classique

Trois pièges, chez les constructeurs de machines :

- « Beckhoff s'en occupe. » Beckhoff corrige TwinCAT et publie l'avis, mais son
  correctif n'arrive pas tout seul dans les machines que vous avez livrées.
- « La machine est réceptionnée, c'est le client qui gère. » Le client l'exploite,
  mais vous restez le fabricant pendant toute la période d'assistance.
- « On verra quelle version tourne quand il le faudra. » Trois ans après la
  livraison, plus personne ne le sait : l'information est restée dans la tête du
  metteur en service.

Un autre fabricant d'automates a montré ce que cela coûte. Entre novembre 2023 et
janvier 2024, des attaquants ont pris la main sur au moins 75 automates Unitronics,
dont 34 dans des réseaux d'eau aux États-Unis : ils étaient joignables depuis
internet, avec le mot de passe par défaut ou sans mot de passe. Les attaquants ont
effacé le programme et chargé le leur, vide : les installations ont cessé de
fonctionner comme prévu. Ces automates sont parfois revendus sous d'autres marques
([avis de la CISA][cisa]) : pour savoir qu'une telle alerte vous concerne, il faut
savoir ce qu'il y a dans vos armoires.

À notre connaissance, en décembre 2026, aucun avis Beckhoff ne signale une attaque
de ce genre, mais ses avis décrivent ce qui la rendrait possible. Un paquet réseau
forgé suffisait à arrêter un automate TwinCAT utilisant le pilote Profinet, sans mot
de passe, jusqu'au redémarrage ([VDE-2019-019][vde-pn]). Plus récemment, un
utilisateur authentifié pouvait exécuter ses propres commandes sur un PC industriel,
à distance, par l'interface web du Device Manager ([VDE-2025-092][vde-dm]). Les deux
failles sont corrigées : encore faut-il savoir quelles machines livrées portent la
version touchée.

## La technique : inventaire, abonnement, tri

Le minimum tient en deux gestes, sans rien programmer : les versions dans le dossier
machine (étape 1) et le flux RSS (étape 2). Le script de l'étape 3 automatise le
rapprochement quand le parc grandit.

### 1. Compléter le dossier machine

Le dossier de chaque machine contient déjà les schémas électriques et la
nomenclature des pièces. Ajoutez-y les versions logicielles, relevées à la mise en
service et mises à jour à chaque intervention. Un exemple fictif :

| Machine M-2025-003 | Version relevée le 14.03.2025 |
| --- | --- |
| Système | Windows 10 IoT Enterprise LTSC 2021 |
| TwinCAT 3.1 | build 4024.56 |
| Fonctions TwinCAT | TF2000-HMI-Server 1.12.760.59 |
| Routeur de télémaintenance | firmware 7.2.1 |

C'est la base de la nomenclature des logiciels, ou SBOM, que demande le CRA
(annexe I, partie II, point 1).

Pour le script de l'étape 3, la même information tient en une ligne par machine :

```json
{
  "M-2024-017": ["TwinCAT 3.1 driver", "TwinCAT 3.1 4026"],
  "M-2025-003": ["TwinCAT 3.1 4024", "TF2000-HMI-Server"],
  "M-2026-011": ["TwinCAT/BSD"]
}
```

Notez les produits sous le nom que Beckhoff utilise dans ses avis, référence
commerciale comprise : l'avis du serveur HMI parle de `TF2000-HMI-Server`, pas de
« TwinCAT 3 HMI Server », et l'avis TcRouter range les pilotes de TwinCAT sous
`TwinCAT 3.1 driver`.

Nous n'avons pas trouvé de SBOM de TwinCAT ni des PC industriels Beckhoff : ni sa
page sur la [réglementation][bk-reg], ni sa page d'[avis de sécurité][bk-adv] n'en
mentionnaient en décembre 2026. Le règlement n'oblige pas un fabricant à remettre
son SBOM à ses clients (annexe II, point 9), mais rien n'empêche de le demander à
votre interlocuteur Beckhoff, avec la durée pendant laquelle vos versions recevront
des correctifs.

Pour le logiciel que vous développez vous-même, l'[épisode 5](CRA-Dev-05-SBOM-DTRACK.md)
montre comment surveiller son SBOM avec Dependency-Track.

### 2. S'abonner aux avis

Beckhoff publie ses avis de sécurité avec [CERT@VDE][certvde], la plateforme où
plusieurs fabricants d'automatisme publient les leurs.

- **Le minimum, en dix minutes : le flux RSS.** Ajoutez le
  [flux Beckhoff de CERT@VDE][rss-bk] à un lecteur RSS ou à une alerte par e-mail.
  La [liste des flux][rss-all] couvre aussi les autres fabricants de votre armoire.
- **Pour automatiser : le flux CSAF.** CSAF est le format standard des avis de
  sécurité, fait pour être lu par un programme : les mêmes avis, avec les produits
  et les versions touchés. Le point d'entrée est le fichier
  [`provider-metadata.json`][csaf-meta] de Beckhoff, qui donne aussi le contact de
  son équipe sécurité : `product-securityincident@beckhoff.com`.

### 3. Croiser les avis avec vos machines

Le script de l'[exemple][ex] lit les avis Beckhoff et cherche les produits touchés
dans votre inventaire. Python seul, sans dépendance. La date, facultative, limite la
sortie aux avis publiés ou mis à jour depuis ce jour :

```bash
python3 check_advisories.py inventory.json 2025-06-01
```

Sortie au 9 décembre 2026 ; elle change à chaque nouvel avis ou mise à jour d'avis :

```text
VDE-2025-106  2026-12-09  Beckhoff: XSS Vulnerability in TwinCAT 3 HMI Server
  CVE : CVE-2025-41768
  Machines à trier : M-2025-003
VDE-2026-087  2026-11-11  Beckhoff: Exposed IOCTLs with insufficient access control in TcRouter.sys
  CVE : CVE-2026-18767, CVE-2026-18768, CVE-2026-18769
  Machines à trier : M-2024-017
VDE-2025-092  2026-01-27  Beckhoff: Privilege escalation and information leak via Beckhoff Device Manager
  CVE : CVE-2025-41726, CVE-2025-41727, CVE-2025-41728
  Machines à trier : M-2026-011
```

Le script compare les noms de produits, pas les versions : il dit « à trier », pas
« vulnérable ». Chaque avis donne les versions touchées, à comparer avec votre
dossier machine.

### 4. Trier chaque avis, et garder la trace

Pour chaque machine sortie par le script :

1. **La version installée est-elle touchée ?** Le dossier machine répond, si les
   versions y sont.
2. **La faille est-elle atteignable sur cette machine ?** Regardez trois choses : la
   machine est-elle isolée ou reliée au réseau de l'usine, la fonction touchée
   est-elle installée, quel accès l'attaque demande-t-elle. L'avis TcRouter demande
   un accès local au PC, mais un compte sans privilèges suffit alors pour en prendre
   le contrôle complet. L'avis HMI Server demande un attaquant qui a déjà des droits
   élevés.
3. **Comment livrer le correctif ?** C'est à vous de le mettre à disposition, sans
   délai et gratuitement (annexe I, partie II, point 8). L'installation se planifie
   avec le client : sur une machine en production, mettre à jour TwinCAT demande en
   général un arrêt planifié et un essai des fonctions de la machine, parfois une
   nouvelle validation. En attendant, proposez une mesure d'attente : isoler la
   machine du réseau, désactiver le service concerné.
4. **Que dire au client ?** Un correctif se livre avec un message qui dit quoi
   faire (annexe I, partie II, point 8). Si la faille est exploitée, vous informez
   les clients touchés et vous notifiez sous 24 heures (article 14).

Notez la décision et sa date dans le dossier machine : c'est la trace écrite que
le CRA demande. Le format VEX, un fichier qui dit pour chaque faille si votre
produit est touché, sert exactement à ça : voir l'[épisode 1](CRA-Dev-01-SBOM-VEX.md).

## Ce que la veille ne couvre pas

- **Les autres fournisseurs** : Windows sur le PC industriel, le routeur de
  télémaintenance, les variateurs, votre propre programme automate. Chacun publie
  ses avis ailleurs, à ajouter à l'inventaire.
- **Les noms mal saisis** : un produit noté sous un autre nom que celui de l'avis
  ne sort jamais, et le script ne signale rien.
- **Les versions** : le script s'arrête au nom du produit. Les avis CSAF donnent
  pourtant les versions touchées sous une forme lisible par un programme : la
  comparaison peut s'automatiser.
- **Le délai** : un avis publié n'est pas une faille corrigée sur le terrain. Sans
  moyen d'intervenir sur les machines livrées, à distance ou sur site, la veille
  vous dit que vous êtes exposé, mais pas comment corriger.
- **Les failles non publiées** : le flux ne montre que ce que Beckhoff a déjà
  annoncé.

## Trois choses à savoir

1. **Cinq ans est un plancher, pas la règle.** La période d'assistance doit refléter
   la durée d'utilisation attendue, et une machine tourne souvent quinze ou vingt
   ans. Vous n'êtes pas tenu de vous aligner sur cette durée, mais vous devez
   justifier la vôtre par écrit, dans la documentation technique. La durée de
   support de vos composants, TwinCAT compris, fait partie des critères
   (article 13, paragraphe 8 ; [FAQ de la Commission][faq]).
2. **Une machine unique est concernée aussi** : les exigences valent pour chaque
   produit, « fabriqué individuellement ou produit en série » (considérant 38). Si
   elle est conçue sur mesure pour un client professionnel, vous pouvez, par accord
   explicite avec lui, déroger à deux exigences seulement : la configuration
   sécurisée par défaut et la gratuité des mises à jour de sécurité (annexe I,
   partie I, point 2, b), et partie II, point 8).
3. **Le marquage CE machines ne suffit pas.** Le CRA et le règlement Machines
   (UE) 2023/1230 s'ajoutent, avec chacun son évaluation de la conformité. Le
   travail fait pour le CRA peut servir aux exigences de cybersécurité du règlement
   Machines, à condition de le démontrer (considérant 53 ;
   [FAQ de la Commission][faq]).

## À retenir

Beckhoff publie ses avis de sécurité dans un format standard, lisible par machine.
Il vous reste quatre gestes : noter dans chaque dossier machine ce qui tourne dans
l'armoire, lire les avis au fil de l'eau, décider pour chacun, par écrit, ce que
vous faites chez vos clients, et savoir à l'avance où notifier sous 24 heures.

---

*Épisode précédent : [Qui a fait quoi, et quand ? Journaliser l'activité de
sécurité](CRA-Dev-09-Security-Logs.md).*

*Code d'accompagnement, dans [`examples/10-composants-beckhoff`][ex] : le script qui
croise les avis CSAF de Beckhoff avec un inventaire de machines.*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=fr
[anssi]: https://cyber.gouv.fr/reglementation/cybersecurite-des-produits/cyber-resilience-act/questions-frequentes-sur-le-cra/
[cisa]: https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a
[vde-pn]: https://certvde.com/en/advisories/VDE-2019-019/
[vde-dm]: https://certvde.com/en/advisories/VDE-2025-092/
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/976057355.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://certvde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff
