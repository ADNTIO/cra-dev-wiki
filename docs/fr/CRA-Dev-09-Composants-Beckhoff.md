---
title: "CRA et Beckhoff : suivre les failles TwinCAT"
description: >-
  Constructeur de machines Beckhoff : ce que le CRA impose (art. 13 et 14) et
  comment suivre les avis TwinCAT via CERT@VDE et CSAF, avec un script Python.
---

# La faille est chez Beckhoff, la machine est à vous : suivre les avis de vos fournisseurs

> **CRA & Dev #9** · [Série « CRA & Dev »](index.md) · Lecture : environ 6 min · Automatisme, Python ·
> Exemple : [`examples/09-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/09-composants-beckhoff)

Une machine spéciale, c'est souvent peu de code maison et beaucoup de briques
achetées : un PC industriel Beckhoff, TwinCAT, un serveur HMI, parfois Windows. Le
jour où Beckhoff publie une faille dans TwinCAT, une question tombe :

> qui doit agir, Beckhoff ou nous ?

## Ce que demande le CRA

Le [Cyber Resilience Act][cra] répond sans ambiguïté : celui qui vend la machine sous
son nom est son fabricant (article 3, point 13), et il répond de toute la machine.

- **Article 13, paragraphe 5** : quand il intègre des composants de tiers, le
  fabricant fait preuve de diligence raisonnable pour qu'ils ne compromettent pas la
  cybersécurité du produit. Le considérant 34 précise que la gestion des
  vulnérabilités vaut pour le produit « dans son entièreté, y compris à tous les
  composants intégrés ».
- **Article 13, paragraphe 6** : s'il découvre une faille dans un composant, il la
  signale à celui qui le maintient, et y remédie dans son propre produit.
- **Article 13, paragraphe 7** : il documente les vulnérabilités dont il prend
  connaissance, y compris les informations fournies par des tiers, et met à jour son
  évaluation des risques.
- **Article 14** : si une faille est activement exploitée, c'est lui qui la notifie
  au CSIRT coordinateur et à l'ENISA, via la plateforme unique de signalement, avec
  une alerte précoce sous 24 heures.

Beckhoff reste fabricant de ses propres produits : il corrige TwinCAT et publie
l'avis. Mais son correctif n'arrive pas tout seul dans les machines déjà livrées.
C'est votre travail.

Pour les machines mises sur le marché avant le 11 décembre 2027, seule l'obligation
de notification de l'article 14 s'applique déjà, depuis le 11 septembre 2026
(article 69, paragraphe 3). Les obligations de l'article 13 valent pour les machines
mises sur le marché ensuite, ou modifiées substantiellement (article 69,
paragraphe 2). La veille, elle, est la même pour tout le parc.

```mermaid
flowchart LR
  B["Beckhoff<br/><i>corrige, publie l'avis</i>"] --> C["CERT@VDE<br/>RSS · CSAF"]
  C --> F["Vous, fabricant de la machine<br/><i>trier, corriger, informer</i>"]
  F --> U["Vos clients<br/><i>machines en service</i>"]
  F -. "faille trouvée chez vous<br/>(art. 13, § 6)" .-> B
```

## Le piège classique

- « Beckhoff s'en occupe. » Beckhoff corrige son produit, pas votre parc.
- Personne ne sait quelle version de TwinCAT tourne sur la machine livrée il y a
  trois ans : chaque machine est unique, et l'inventaire est resté dans la tête du
  metteur en service.
- On attend qu'un client pose la question.

## La technique : inventaire, abonnement, tri

### 1. Tenir l'inventaire de chaque machine livrée

C'est la base, et c'est l'esprit de la nomenclature des logiciels (SBOM) de
l'Annexe I, partie II, point 1 : pour chaque machine, les composants et leur
version. Une ligne par machine suffit pour commencer :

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

Beckhoff ne publie pas de SBOM de TwinCAT ni de ses PC industriels : ni sa page
sur la [réglementation][bk-reg], ni sa page d'[avis de sécurité][bk-adv] n'en
mentionnent. Demandez-le, avec la durée pendant laquelle vos versions recevront
des correctifs.

Pour le logiciel que vous développez vous-même, l'[épisode 5](CRA-Dev-05-SBOM-DTRACK.md)
montre comment surveiller son SBOM avec Dependency-Track. Ici, il s'agit des
composants achetés, sans SBOM du fournisseur.

### 2. S'abonner aux avis, au bon endroit

Beckhoff publie ses avis de sécurité avec [CERT@VDE][certvde], la plateforme où
plusieurs fabricants d'automatisme publient les leurs. Deux façons de les suivre :

- **un flux RSS**, pour être prévenu : le [flux Beckhoff de CERT@VDE][rss-bk]. La
  [liste des flux][rss-all] couvre aussi les autres fabricants de votre armoire ;
- **un flux CSAF**, pour automatiser : des avis au format JSON standard, lisibles
  par un script. Leur point d'entrée est le fichier
  [`provider-metadata.json`][csaf-meta] de Beckhoff, qui donne aussi le contact de
  son équipe sécurité, `product-securityincident@beckhoff.com`.

### 3. Croiser les avis avec l'inventaire

Le script de l'[exemple][ex] lit le flux CSAF de Beckhoff, ouvre chaque avis et
cherche les produits touchés (`known_affected`, `first_affected`, `last_affected`)
dans l'inventaire. Python seul, sans dépendance :

```python
def product_names(branches, prefix=""):
    """Map each CSAF product_id to its full name."""
    names = {}
    for b in branches:
        name = f"{prefix} {b['name']}".strip()
        if "product" in b:
            names[b["product"]["product_id"]] = name
        names.update(product_names(b.get("branches", []), name))
    return names
```

```bash
python3 check_advisories.py inventory.json 2025-06-01
```

```text
VDE-2025-106  2026-12-04  Beckhoff: XSS Vulnerability in TwinCAT 3 HMI Server
  CVE : CVE-2025-41768
  Machines à trier : M-2025-003
VDE-2026-087  2026-11-11  Beckhoff: Exposed IOCTLs with insufficient access control in TcRouter.sys
  CVE : CVE-2026-18767, CVE-2026-18768, CVE-2026-18769
  Machines à trier : M-2024-017
VDE-2025-092  2026-01-27  Beckhoff: Privilege escalation and information leak via Beckhoff Device Manager
  CVE : CVE-2025-41726, CVE-2025-41727, CVE-2025-41728
  Machines à trier : M-2026-011
```

Le rapprochement se fait sur le nom du produit, pas sur la version : le script
dit « à trier », pas « vulnérable ». Les avis donnent les plages de versions
touchées (`vers:semver/>=1.0.0|<3.1.0.2365`), à comparer à la main ou à automatiser
ensuite.

### 4. Trier chaque avis, et garder la trace

Pour chaque machine sortie par le script :

1. **La version installée est-elle dans la plage touchée ?**
2. **La faille est-elle atteignable sur cette machine ?** Port exposé, fonction
   activée, accès local seulement : l'avis TcRouter, par exemple, suppose un
   attaquant déjà connecté localement au PC, et l'avis HMI Server un attaquant
   disposant de droits élevés.
3. **Comment livrer le correctif ?** Mise à jour à distance, intervention planifiée,
   ou mesure de contournement en attendant.
4. **Faut-il prévenir le client ?** Et, si la faille est activement exploitée,
   notifier sous 24 heures (article 14).

Notez la décision et sa date : c'est la documentation que demande l'article 13,
paragraphe 7. Le format VEX vu dans l'[épisode 1](CRA-Dev-01-SBOM-VEX.md) sert
exactement à ça.

## Modèle de menace : ce que la veille ne couvre pas

- **Les autres fournisseurs** : Windows sur le PC industriel, le routeur de
  télémaintenance, les variateurs, votre propre code PLC. Chacun a son canal d'avis,
  à ajouter à l'inventaire.
- **Les versions** : le script s'arrête au nom du produit, la comparaison des
  plages reste à faire.
- **Le délai** : un avis publié n'est pas une faille corrigée sur le terrain. Sans
  moyen de mise à jour des machines livrées, la veille ne sert qu'à savoir qu'on est
  exposé.
- **Les failles non publiées** : le flux ne montre que ce que Beckhoff a déjà
  annoncé.

## Trois choses à savoir

1. **Vous êtes le fabricant de la machine**, même si presque tout vient de Beckhoff.
   Le CRA ne transfère pas votre responsabilité à vos fournisseurs.
2. **La veille commence par l'inventaire.** Un avis ne sert à rien si vous ne savez
   pas quelles machines portent la version touchée.
3. **Le CRA ne vise que les machines mises à disposition sur le marché de l'UE**
   (article 2). Une machine vendue seulement en Suisse n'est pas concernée, mais la
   bonne pratique reste la même.

## À retenir

Beckhoff publie ses failles, proprement, dans un format lisible par machine. Il vous
reste trois gestes : savoir ce qui tourne dans chaque machine livrée, lire les avis
au fil de l'eau, et décider pour chacun, par écrit, ce que vous faites chez vos
clients.

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=fr
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/216172783089841163.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://cert.vde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://www.certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/09-composants-beckhoff
