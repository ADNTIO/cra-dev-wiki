---
title: "CRA et Beckhoff : suivre les failles TwinCAT"
description: >-
  Constructeur de machines Beckhoff : ce que le CRA vous impose et comment suivre
  les avis TwinCAT via CERT@VDE et CSAF, avec un script Python.
---

# Le composant vient de Beckhoff, la machine est à vous : suivre les avis de vos fournisseurs

> **CRA & Dev #10** · [Série « CRA & Dev »](index.md) · Lecture : environ 7 min · Automatisme, Python ·
> Exemple : [`examples/10-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff)

Vous construisez des machines spéciales. Dans l'armoire : un PC industriel Beckhoff,
TwinCAT, un serveur HMI, un routeur de télémaintenance. Votre savoir-faire, c'est le
process, la mécanique et le programme automate. Le reste, vous l'achetez.

Un jour, Beckhoff publie un avis de sécurité sur TwinCAT. Au bureau d'études comme
au SAV, la même question tombe :

> c'est à Beckhoff de s'en occuper, ou à nous ?

## Ce que le CRA change pour vous

### Votre machine est concernée

Le [Cyber Resilience Act][cra] (CRA) est le règlement européen sur la cybersécurité
des produits. Si votre machine contient un PC ou un automate relié à un réseau,
celui de l'usine, une supervision ou un routeur de télémaintenance, elle est
concernée.

Deux questions fréquentes :

- **« C'est une machine unique. »** Le CRA s'applique aussi aux pièces uniques, pas
  seulement aux séries. Une machine conçue pour un client professionnel précis peut
  toutefois être un produit « sur mesure » : par accord explicite avec ce client,
  vous pouvez déroger à deux exigences seulement, la configuration sécurisée par
  défaut et la gratuité des mises à jour de sécurité. Tout le reste s'applique.
- **« On a déjà le marquage CE machines. »** Les deux règlements s'ajoutent. Ils se
  recoupent toutefois : le travail fait pour le CRA aide à couvrir les exigences
  de cybersécurité du règlement Machines.

### C'est vous le fabricant

Vous vendez la machine sous votre nom : pour le CRA, vous en êtes le fabricant,
composants achetés compris. Concrètement :

- **Vérifier ce que vous intégrez** : un composant acheté ne doit pas affaiblir la
  sécurité de la machine.
- **Suivre les failles de toute la machine**, TwinCAT compris, et garder une trace
  écrite de ce que vous décidez.
- **Prévenir le fournisseur** si vous trouvez vous-même une faille dans son
  composant, et la corriger dans votre machine.
- **Assurer ce suivi pendant la durée de vie prévue de la machine**, cinq ans au
  minimum.
- **Alerter les autorités si une faille est exploitée** par des attaquants : une
  première alerte sous 24 heures, puis un suivi. Et prévenir les clients touchés.

Une machine tourne souvent quinze ou vingt ans. La date de fin de support de votre
version de TwinCAT vous concerne donc directement.

### Et les machines déjà livrées ?

Pour les machines livrées avant le 11 décembre 2027, une seule obligation
s'applique déjà : alerter les autorités si une faille est exploitée. Le reste vaut
pour les machines livrées après cette date, ou fortement modifiées. La veille, elle,
se fait de la même façon pour tout le parc.

### Qui fait quoi

Beckhoff corrige TwinCAT et publie l'avis. Mais son correctif n'arrive pas tout seul
dans les machines que vous avez livrées.

**Cas 1 : Beckhoff publie un avis.**

```mermaid
flowchart LR
  B1["Beckhoff<br/><i>corrige, publie</i>"] --> C1["CERT@VDE<br/><i>diffuse l'avis</i>"]
  C1 --> F1["Vous<br/><i>vérifiez chaque machine,<br/>décidez, notez</i>"]
  F1 --> U1["Clients<br/><i>mise à jour<br/>ou contournement</i>"]
  F1 -->|"si exploitée :<br/>alerte sous 24 h"| S1["Autorités<br/><i>CSIRT, ENISA</i>"]
```

Si l'avis porte sur une faille activement exploitée, et qu'elle est exploitable sur
vos machines, vous la notifiez vous aussi : Beckhoff notifie pour son composant,
vous pour votre machine.

**Cas 2 : vous trouvez la faille dans un composant Beckhoff.**

```mermaid
flowchart TB
  F2["Vous"] -->|"prévenir"| B2["Beckhoff"]
  F2 -->|"si exploitée :<br/>alerte sous 24 h"| S2["Autorités<br/><i>CSIRT national, ENISA</i>"]
  F2 -->|"si exploitée :<br/>informer"| U2["Clients touchés"]
```

## Le piège classique

- « Beckhoff s'en occupe. » Beckhoff corrige son produit, pas votre parc.
- « La machine est réceptionnée, c'est le client qui gère. » Le client l'exploite,
  mais vous restez le fabricant pendant toute la durée de suivi.
- Personne ne sait quelle version de TwinCAT tourne sur la machine livrée il y a
  trois ans : l'information est restée dans la tête du metteur en service.

## La technique : inventaire, abonnement, tri

### 1. Compléter le dossier machine

Le dossier de chaque machine contient déjà les schémas électriques et la
nomenclature des pièces. Ajoutez-y les versions logicielles : build de TwinCAT,
système (Windows ou TwinCAT/BSD), fonctions TwinCAT installées (références TF),
firmware des équipements réseau. C'est la base de la nomenclature des logiciels, ou
SBOM, que demande le CRA. Relevez ces versions à la mise en service, et mettez-les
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

1. **Vous êtes le fabricant de la machine**, même unique, même si presque tout vient
   de Beckhoff. Le CRA ne transfère pas votre responsabilité à vos fournisseurs.
2. **La veille commence au dossier machine.** Un avis ne sert à rien si vous ne
   savez pas quelles machines portent la version touchée.
3. **Le CRA ne vise que les machines vendues dans l'UE.** Une machine vendue
   seulement en Suisse n'est pas concernée, mais la bonne pratique reste la même.

## À retenir

Beckhoff publie ses avis de sécurité dans un format standard, lisible par machine.
Il vous reste trois gestes : noter dans chaque dossier machine ce qui tourne dans
l'armoire, lire les avis au fil de l'eau, et décider pour chacun, par écrit, ce que
vous faites chez vos clients.

## Les textes, pour aller plus loin

| Ce que dit l'article | Où c'est écrit dans le CRA |
| --- | --- |
| Votre machine est concernée | Article 2, paragraphe 1 |
| Même une machine unique | Considérant 38 |
| Machine sur mesure : deux dérogations possibles | Annexe I, partie I, point 2, b), et partie II, point 8 ; considérant 64 |
| Lien avec le règlement Machines (UE) 2023/1230 | Considérant 53 (sections 1.1.9 et 1.2.1 de son annexe III) |
| Vous êtes le fabricant | Article 3, point 13 |
| Vérifier les composants achetés | Article 13, paragraphe 5, et considérant 34 |
| Prévenir le fournisseur | Article 13, paragraphe 6 |
| Garder une trace écrite | Article 13, paragraphe 7 |
| Durée de suivi, cinq ans au minimum | Article 13, paragraphe 8 |
| Alerter les autorités, informer les clients | Article 14, paragraphes 1, 2 et 8 |
| Faille exploitée dans un composant : vous notifiez aussi | Article 14, paragraphe 1 ; [FAQ de la Commission][faq], obligations de signalement |
| Machines déjà livrées | Article 69, paragraphes 2 et 3 |
| Seulement les machines vendues dans l'UE | Article 2 |
| SBOM | Annexe I, partie II, point 1 |

---

*Épisode précédent : [Qui a fait quoi, et quand ? Journaliser l'activité de
sécurité](CRA-Dev-09-Security-Logs.md).*

*Code d'accompagnement, dans [`examples/10-composants-beckhoff`][ex] : le script qui
croise les avis CSAF de Beckhoff avec un inventaire de machines.*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=fr
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/216172783089841163.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://cert.vde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://www.certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff
