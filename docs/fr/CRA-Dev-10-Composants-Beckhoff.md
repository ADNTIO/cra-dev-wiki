---
title: "CRA et Beckhoff : suivre les failles TwinCAT"
description: >-
  Constructeur de machines Beckhoff : ce que le CRA vous impose et comment suivre
  les avis TwinCAT via CERT@VDE et CSAF, avec un script Python.
---

# Beckhoff corrige TwinCAT, pas vos machines : suivez les avis de vos fournisseurs

> **CRA & Dev #10** · [Série « CRA & Dev »](index.md) · Lecture : environ 6 min · Automatisme, Python ·
> Exemple : [`examples/10-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff)

## Ce que demande le CRA

Vous construisez des machines spéciales. Dans l'armoire : un PC industriel Beckhoff,
TwinCAT, un serveur HMI, un routeur de télémaintenance. Un jour, Beckhoff publie un
avis de sécurité sur TwinCAT, et la même question tombe au bureau d'études comme au
SAV : c'est à Beckhoff de s'en occuper, ou à nous ?

Pour le [Cyber Resilience Act][cra], c'est à vous. Une machine qui contient un PC ou
un automate relié à un réseau, celui de l'usine, une supervision ou un routeur de
télémaintenance, est concernée (article 2, paragraphe 1). Vous la vendez sous votre
nom : vous en êtes le fabricant, composants achetés compris (article 3, point 13).
Le règlement vous demande de :

- **vérifier ce que vous intégrez** : un composant acheté ne doit pas affaiblir la
  sécurité de la machine (article 13, paragraphe 5) ;
- **suivre les failles de toute la machine**, TwinCAT compris, et garder une trace
  écrite de ce que vous décidez (article 13, paragraphe 7) ;
- **prévenir le fournisseur** si vous trouvez vous-même une faille dans son
  composant, et la corriger dans votre machine (article 13, paragraphe 6) ;
- **assurer ce suivi pendant la durée de vie prévue de la machine**, cinq ans au
  minimum (article 13, paragraphe 8) ;
- **alerter les autorités si une faille est exploitée** par des attaquants : une
  première alerte sous 24 heures, puis un suivi, et prévenir les clients touchés
  (article 14, paragraphes 1, 2 et 8).

Pour les machines livrées avant le 11 décembre 2027, seule cette dernière obligation
s'applique, et elle s'applique déjà. Le reste vaut pour les machines livrées après
cette date, ou fortement modifiées (article 69, paragraphes 2 et 3).

![Cas 1, Beckhoff publie un avis : Beckhoff corrige et publie, CERT@VDE diffuse, vous vérifiez chaque machine et décidez, vos clients mettent à jour ; si la faille est exploitée, vous alertez les autorités sous 24 heures. Cas 2, vous trouvez la faille : vous prévenez Beckhoff dans tous les cas et, si la faille est exploitée, vous alertez les autorités sous 24 heures et informez les clients touchés.](images/beckhoff-qui-fait-quoi.svg)

Si l'avis de Beckhoff porte sur une faille activement exploitée, et qu'elle est
exploitable sur vos machines, vous la notifiez vous aussi : Beckhoff notifie pour
son composant, vous pour votre machine (article 14, paragraphe 1 ;
[FAQ de la Commission][faq]).

## Le piège classique

L'exemple vient d'un autre fabricant d'automates. Entre novembre 2023 et janvier
2024, des attaquants ont pris la main sur au moins 75 automates Unitronics aux
États-Unis, dont 34 dans des réseaux d'eau : ils étaient joignables depuis internet,
avec le mot de passe par défaut ou sans mot de passe. Les attaquants ont effacé le
programme et chargé le leur, vide : les installations ont cessé de fonctionner
comme prévu. Ces automates sont parfois revendus sous d'autres marques
([avis de la CISA][cisa]).

Aucun avis Beckhoff ne signale une attaque de ce genre, mais ses avis décrivent ce
qui la rendrait possible. Un paquet réseau forgé suffisait à arrêter un automate
TwinCAT utilisant le pilote Profinet, sans mot de passe, jusqu'au redémarrage
([VDE-2019-019][vde-pn]). Plus récemment, un utilisateur authentifié pouvait
exécuter ses propres commandes sur un PC industriel, à distance, par l'interface
web du Device Manager ([VDE-2025-092][vde-dm]). Les deux failles sont corrigées :
encore faut-il savoir quelles machines livrées portent la version touchée.

Chez les constructeurs de machines, trois phrases reviennent :

- « Beckhoff s'en occupe. » Beckhoff corrige TwinCAT et publie l'avis, mais son
  correctif n'arrive pas tout seul dans les machines que vous avez livrées.
- « La machine est réceptionnée, c'est le client qui gère. » Le client l'exploite,
  mais vous restez le fabricant pendant toute la durée de suivi. Une machine tourne
  souvent quinze ou vingt ans : la date de fin de support de votre version de
  TwinCAT vous concerne directement.
- Personne ne sait quelle version de TwinCAT tourne sur la machine livrée il y a
  trois ans : l'information est restée dans la tête du metteur en service.

## La technique : inventaire, abonnement, tri

### 1. Compléter le dossier machine

Le dossier de chaque machine contient déjà les schémas électriques et la
nomenclature des pièces. Ajoutez-y les versions logicielles : build de TwinCAT,
système (Windows ou TwinCAT/BSD), fonctions TwinCAT installées (références TF),
firmware des équipements réseau. C'est la base de la nomenclature des logiciels, ou
SBOM, que demande le CRA (annexe I, partie II, point 1). Relevez ces versions à la mise en service, et mettez-les
à jour à chaque intervention.

Une ligne par machine suffit pour commencer :

```json
{
  "M-2024-017": ["TwinCAT 3.1 driver", "TwinCAT 3.1 4026"],
  "M-2025-003": ["TwinCAT 3.1 4024", "TF2000-HMI-Server"],
  "M-2026-011": ["TwinCAT/BSD"]
}
```

Notez les produits sous le nom que Beckhoff utilise dans ses avis, référence
commerciale comprise : l'avis du serveur HMI parle de `TF2000-HMI-Server`, pas de
« TwinCAT 3 HMI Server ».

Nous n'avons pas trouvé de SBOM de TwinCAT ni des PC industriels Beckhoff : ni sa
page sur la [réglementation][bk-reg], ni sa page d'[avis de sécurité][bk-adv] n'en
mentionnaient en décembre 2026. Demandez-le, avec la durée pendant laquelle vos
versions recevront des correctifs : c'est ce qui vous permet de fixer votre propre
durée de suivi.

Pour le logiciel que vous développez vous-même, l'[épisode 5](CRA-Dev-05-SBOM-DTRACK.md)
montre comment surveiller son SBOM avec Dependency-Track.

### 2. S'abonner aux avis

Beckhoff publie ses avis de sécurité avec [CERT@VDE][certvde], la plateforme où
plusieurs fabricants d'automatisme publient les leurs.

- **Pour commencer, le flux RSS** : le [flux Beckhoff de CERT@VDE][rss-bk], dans un
  lecteur RSS ou une alerte par e-mail. La [liste des flux][rss-all] couvre aussi
  les autres fabricants de votre armoire.
- **Pour automatiser, le flux CSAF** : les mêmes avis dans un format standard,
  lisible par un script. Le point d'entrée est le fichier
  [`provider-metadata.json`][csaf-meta] de Beckhoff, qui donne aussi le contact de
  son équipe sécurité : `product-securityincident@beckhoff.com`.

### 3. Croiser les avis avec vos machines

Le script de l'[exemple][ex] lit les avis Beckhoff et cherche les produits touchés
dans votre inventaire. Python seul, sans dépendance :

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

1. **La version installée est-elle touchée ?** Le dossier machine répond.
2. **La faille est-elle atteignable sur cette machine ?** Machine isolée ou reliée
   au réseau de l'usine, fonction installée ou non, accès sur place seulement :
   l'avis TcRouter, par exemple, demande un accès local au PC, mais un compte ou un
   processus sans privilèges suffit pour en prendre le contrôle complet ; l'avis
   HMI Server, lui, demande un attaquant disposant de droits élevés.
3. **Comment livrer le correctif ?** Sur une machine en production, mettre à jour
   TwinCAT demande en général un arrêt planifié et un essai des fonctions de la
   machine, parfois une nouvelle validation avec le client. Planifiez-le avec lui,
   et proposez une mesure d'attente : isoler la machine du réseau, désactiver le
   service concerné.
4. **Faut-il prévenir le client ?** Et, si la faille est exploitée, alerter les
   autorités sous 24 heures.

Notez la décision et sa date dans le dossier machine : c'est la trace écrite que
le CRA demande. Le format VEX vu dans l'[épisode 1](CRA-Dev-01-SBOM-VEX.md) sert
exactement à ça.

## Modèle de menace : ce que la veille ne couvre pas

- **Les autres fournisseurs** : Windows sur le PC industriel, le routeur de
  télémaintenance, les variateurs, votre propre programme automate. Chacun publie
  ses avis ailleurs, à ajouter à l'inventaire.
- **Les versions** : le script s'arrête au nom du produit, la comparaison des
  versions reste à faire.
- **Le délai** : un avis publié n'est pas une faille corrigée sur le terrain. Sans
  moyen d'intervenir sur les machines livrées, à distance ou sur site, la veille
  vous dit que vous êtes exposé, mais pas comment corriger.
- **Les failles non publiées** : le flux ne montre que ce que Beckhoff a déjà
  annoncé.

## Trois choses à savoir

1. **Une machine unique est concernée aussi** : les exigences valent pour chaque
   produit, « fabriqué individuellement ou produit en série » (considérant 38). Si
   elle est conçue sur mesure pour un client professionnel, vous pouvez, par accord
   explicite avec lui, déroger à deux exigences seulement : la configuration
   sécurisée par défaut et la gratuité des mises à jour de sécurité (annexe I,
   partie I, point 2, b), et partie II, point 8).
2. **Le marquage CE machines ne suffit pas.** Le CRA et le règlement Machines
   (UE) 2023/1230 s'ajoutent. Ils se recoupent toutefois : le travail fait pour le
   CRA aide à couvrir les exigences de cybersécurité du règlement Machines
   (considérant 53).
3. **Le CRA ne vise que les machines vendues dans l'UE** (article 2). Une machine
   vendue seulement en Suisse n'est pas concernée, mais la bonne pratique reste la
   même.

## À retenir

Beckhoff publie ses avis de sécurité dans un format standard, lisible par machine.
Il vous reste trois gestes : noter dans chaque dossier machine ce qui tourne dans
l'armoire, lire les avis au fil de l'eau, et décider pour chacun, par écrit, ce que
vous faites chez vos clients.

---

*Épisode précédent : [Qui a fait quoi, et quand ? Journaliser l'activité de
sécurité](CRA-Dev-09-Security-Logs.md).*

*Code d'accompagnement, dans [`examples/10-composants-beckhoff`][ex] : le script qui
croise les avis CSAF de Beckhoff avec un inventaire de machines.*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=fr
[cisa]: https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-335a
[vde-pn]: https://certvde.com/en/advisories/VDE-2019-019/
[vde-dm]: https://certvde.com/en/advisories/VDE-2025-092/
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/216172783089841163.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://cert.vde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://www.certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff
