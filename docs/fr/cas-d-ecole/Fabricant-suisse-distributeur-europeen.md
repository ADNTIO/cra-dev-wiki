---
description: >-
  Un fabricant suisse qui vend dans l'UE par un partenaire reste fabricant au sens du CRA ; son partenaire est importateur et doit vérifier son travail avant de vendre. Qui fait quoi, le signalement des vulnérabilités, ce qu'il faut tenir prêt et ce qu'il faut écrire dans le contrat de distribution.
---

# Fabricant suisse, distributeur européen : qui fait quoi sous le CRA

> **CRA & Dev · Cas d'école** · [Série « CRA & Dev »](../index.md) · Lecture : environ 3 min ·
> Pour dirigeants et responsables techniques

!!! note "Information technique, pas un avis juridique"
    Cette page résume le règlement pour des équipes techniques et des dirigeants.
    Pour un cas réel, faites valider votre situation par un juriste.

## Le cas

Un fabricant suisse vend ses contrôleurs en Allemagne par un distributeur allemand.
Il pense que le [Cyber Resilience Act][cra] est le problème de son distributeur.
C'est faux, et c'est son propre canal de vente qu'il met en jeu.

<!-- TODO(Florian) : ajouter le lien du post LinkedIn et décider si les praticiens
     sont crédités nommément. -->
Cette page fait la synthèse d'un cas d'école publié sur LinkedIn et des réponses de
plusieurs praticiens du CRA à cette discussion.

## Qui fait quoi

**Le fabricant suisse reste fabricant.** Le CRA s'applique aux produits mis à
disposition sur le marché de l'UE (article 2, paragraphe 1), quel que soit le pays du
fabricant. Est fabricant celui qui développe ou fait fabriquer le produit et le
commercialise sous son nom ou sa marque (article 3, point 13). À lui l'évaluation des
risques, la documentation technique, l'évaluation de la conformité et la gestion des
vulnérabilités pendant une période d'assistance d'au moins cinq ans (article 13,
paragraphes 2, 3, 8 et 12). Il peut nommer un mandataire dans l'UE, mais pas lui
confier ces obligations-là (article 18, paragraphe 2).

**Le partenaire européen est importateur.** Établi dans l'UE, il met sur le marché un
produit qui porte le nom d'un fabricant établi hors de l'UE (article 3, point 16).
Avant de le vendre, il s'assure que le produit est conforme et que les processus de
gestion des vulnérabilités du fabricant le sont aussi ; que l'évaluation de la
conformité a été faite ; que la documentation technique existe ; que le produit porte
le marquage CE, avec la déclaration UE de conformité et une notice dans une langue
que les utilisateurs comprennent aisément (article 19, paragraphes 1 et 2 ; voir aussi le [résumé de la Commission][sum]).
S'il a des raisons de croire que le produit n'est pas conforme, il ne le met pas sur
le marché (article 19, paragraphe 3). Conséquence : **un fabricant qui néglige ses
obligations ferme son propre canal de vente.**

**Sauf si le partenaire vend sous sa propre marque.** Un importateur ou un
distributeur qui met le produit sur le marché sous son nom ou sa marque, ou qui le
modifie substantiellement, est considéré comme fabricant et soumis aux articles 13
et 14 (article 21). Le fabricant suisse devient alors son fournisseur, et le partenaire doit
faire preuve de diligence sur ce composant (article 13, paragraphe 5).

**Le signalement reste au fabricant.** Depuis le 11 septembre 2026 (article 71), le
fabricant notifie toute vulnérabilité activement exploitée et tout incident grave :
alerte précoce sous 24 heures, notification sous 72 heures, puis rapport final
(article 14, paragraphes 1 à 4), par la plateforme unique de signalement. Sans
établissement principal dans l'UE, il notifie au CSIRT de l'État membre de son
mandataire ; à défaut, de son importateur (celui qui met sur le marché le plus de ses
produits) ; à défaut, de son distributeur ; à défaut, de celui où se trouvent le plus
d'utilisateurs (article 14, paragraphe 7 ; voir la [FAQ de l'ANSSI][anssi]). De son
côté, l'importateur qui apprend une vulnérabilité en informe le fabricant sans retard
injustifié (article 19, paragraphe 5).

**En Suisse, rien ne change pour l'instant.** La Suisse est membre de l'AELE mais pas
de l'[EEE][efta] : le CRA ne s'applique pas aux ventes en Suisse, seulement à celles
dans l'UE. Le règlement est marqué « présentant de l'intérêt pour l'EEE » : pour la
Norvège, l'Islande ou le Liechtenstein, vérifiez sa reprise dans l'accord EEE. Le
25 septembre 2026, le [Conseil fédéral][cf] a chargé le DDPS d'élaborer d'ici
juin 2027 un projet de loi fédérale sur la cybersécurité, fondé sur le CRA, qui sera
ensuite mis en consultation.

## En pratique

**Ce que le fabricant tient prêt pour son importateur**

- **Une classification qu'il sait justifier** : produit par défaut, important
  (classe I ou II) ou critique, selon sa fonctionnalité principale (articles 7 et 8,
  annexes III et IV ; [FAQ de la Commission][faq], section 3).
- **La voie d'évaluation de la conformité correspondante** : contrôle interne, examen
  UE de type ou assurance qualité complète (article 32).
- **Des preuves de gestion des vulnérabilités** : SBOM, point de contact unique,
  politique de divulgation coordonnée (article 13, paragraphes 8 et 17 ; annexe I,
  partie II). Voir les épisodes [1](../CRA-Dev-01-SBOM-VEX.md) et
  [5](../CRA-Dev-05-SBOM-DTRACK.md).
- **Une période d'assistance engagée**, avec sa date de fin indiquée à l'achat
  (article 13, paragraphes 8 et 19).
- Ce que l'importateur contrôle sur la boîte : marquage CE, déclaration UE, notice que
  les utilisateurs allemands comprennent, numéro d'identification, coordonnées du fabricant (article 19,
  paragraphe 2).

**Ce qu'il faut écrire dans le contrat de distribution**

- **Un contact nommé de chaque côté** pour les vulnérabilités et les incidents.
- **Un délai chiffré de transmission** des vulnérabilités de l'importateur vers le
  fabricant. Le règlement dit « sans retard injustifié » ; un chiffre évite d'en
  débattre le jour où une vulnérabilité est exploitée, avec 24 heures pour l'alerte
  précoce.

Le contrat organise le passage de relais. Il ne déplace pas la responsabilité
légale : les obligations du fabricant et de l'importateur viennent du règlement
(articles 13, 14 et 19), pas du contrat.

!!! info "Lecture de praticiens, pas le texte"
    Le règlement dit ce que l'importateur vérifie, pas jusqu'où. Les praticiens qui
    ont répondu au cas s'attendent à un contrôle de cohérence : une classification
    plausible, une voie d'évaluation qui lui correspond. Leur conseil : se préparer
    comme un fabricant établi dans l'UE.

**Conclusion.** Pour une PME suisse qui veut vendre dans l'UE, le plus simple est de
se conformer en tant que fabricant plutôt que de chercher un montage.

## Sources

- [Règlement (UE) 2024/2847, texte consolidé][cra] : articles 2, 3, 13, 14, 18, 19,
  21, 32 et 71.
- [Résumé du CRA par la Commission][sum], section « Importer ».
- [FAQ de la Commission sur la mise en œuvre du CRA][faq]. Préparée par les services
  de la Commission, elle n'est pas la position officielle de la Commission.
- [Questions fréquentes sur le CRA, ANSSI][anssi].
- [Communiqué du Conseil fédéral du 25 septembre 2026][cf].
- [AELE : l'EEE et les relations avec l'UE][efta].
- Pour les cas limites entre importateur, distributeur et mandataire :
  [lignes directrices de la Commission sur l'article 4 du règlement (UE) 2019/1020][art4]
  (2021/C 100/01).

---

*Une technique par épisode : [la liste des épisodes](../index.md).*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/2024-11-20/fra
[sum]: https://digital-strategy.ec.europa.eu/en/policies/cra-summary
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[anssi]: https://cyber.gouv.fr/reglementation/cybersecurite-des-produits/cyber-resilience-act/questions-frequentes-sur-le-cra/
[cf]: https://www.admin.ch/fr/newnsb/zX9oNK8tuI-Z
[efta]: https://www.efta.int/eea
[art4]: https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:52021XC0323(01)
