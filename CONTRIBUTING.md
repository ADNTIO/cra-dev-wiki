# Contribuer / Contributing

[Français](#français) · [English](#english)

---

## Français

Merci de vouloir améliorer le wiki « CRA & Dev ». Ce projet vit grâce aux
relectures. Une coquille, une imprécision technique, un lien mort, une meilleure
formulation, une traduction : tout est utile.

### Vous avez repéré une erreur

Deux façons de contribuer, au choix.

1. Ouvrir une issue, la voie la plus simple, sans aucune connaissance de Git. Allez
   dans l'onglet Issues du dépôt GitHub, puis New issue, et décrivez le problème. Si
   possible, précisez :
   - le fichier concerné, par exemple `docs/fr/CRA-Dev-01-DPAPI.md` ;
   - la nature de l'erreur : technique, orthographe, lien, traduction ;
   - la correction proposée, si vous l'avez.

2. Proposer une Pull Request, pour appliquer directement la correction.
   - Forkez le dépôt, créez une branche (`fix/dpapi-typo`, `trad/en-episode-01`).
   - Faites votre modification.
   - Ouvrez une Pull Request en décrivant le changement et en liant l'issue
     éventuelle avec `Fixes #123`.

### Règles de fond, importantes pour ce wiki

- Ne jamais inventer une source. Toute affirmation technique doit renvoyer à une
  source primaire : doc officielle, whitepaper, RFC, texte réglementaire. Les liens
  se gèrent en style référence markdown, avec les définitions regroupées en bas de
  page.
- Le français est la langue source. Une correction de fond doit d'abord être portée
  en français, puis répercutée en anglais, et inversement pour signaler un décalage.
- Rester dans l'esprit de la série : court, orienté développeur, sans prérequis
  crypto, avec le modèle de menace à la fin.
- Code d'exemple testable. Privilégiez des extraits qui compilent ou s'exécutent, et
  des API vérifiées.

### Trame d'un épisode

Tous les épisodes suivent la même trame, dans cet ordre et avec ces titres :

1. **En-tête** : un `description:` d'une phrase en tête de fichier, le titre (une
   image, deux-points, la technique), puis la ligne
   `> **CRA & Dev #N** · Série · Lecture : environ X min · Plateforme · Exemple`.
2. **`## Ce que demande le CRA`** : le libellé exact du point visé, cité entre
   guillemets, avec sa référence dans le texte : « (Annexe I, partie I, point 2,
   l) », « (article 13, paragraphe 5) ». Pas de tableau de références en fin de
   page.
3. **`## Le piège classique`** : l'erreur que l'on fait tous, en quelques lignes.
4. **`## La technique : …`** : le geste à faire, avec du code ou une commande, en
   étapes numérotées (`### 1. …`) s'il y en a plusieurs. Deux techniques au
   maximum (`## La technique 1`, `## La technique 2`).
5. **Une section libre, si elle est utile**, propre au sujet : un cas particulier,
   ou ce que la technique ne couvre pas (le modèle de menace).
6. **`## Trois choses à savoir`** : trois points numérotés, pas plus.
7. **`## À retenir`** : un seul paragraphe.
8. **Pied de page**, après un filet `---` : épisode précédent, épisode suivant, code
   d'accompagnement dans `examples/NN-sujet/`, puis les définitions de liens.

Visez le minimum que le texte demande, en cinq minutes de lecture environ : ce qui
va au-delà se mentionne en une ligne. Les schémas sont des SVG dans `images/`, un
par langue, dans le style des schémas existants. Un nouvel épisode s'ajoute aussi
au menu (`mkdocs.yml`, avec sa traduction), aux deux pages d'accueil, aux deux
README et au lien « Épisode suivant » de l'épisode précédent.

Les pages qui ne sont pas des épisodes (articles de fond, cas d'école) ne sont pas
tenues à cette trame.

### Style

- Un sujet égale une contribution. Évitez les PR fourre-tout.
- Messages de commit courts et explicites.
- Respectez la structure par langue (`docs/fr/`, `docs/en/`) et le nommage des pages
  (`CRA-Dev-0X-Sujet.md`). Une page et sa traduction partagent le même chemin.

En participant, vous acceptez le [Code de conduite](CODE_OF_CONDUCT.md).

---

## English

Thanks for helping improve the "CRA & Dev" wiki. This project thrives on reviews. A
typo, a technical inaccuracy, a dead link, a better wording, a translation:
everything helps.

### Spotted an error

Two ways to contribute.

1. Open an issue, the easiest way, with no Git knowledge required. Go to the
   repository's Issues tab, then New issue, and describe the problem. If possible,
   include:
   - the file involved, for example `docs/en/CRA-Dev-01-DPAPI.md`;
   - the type of error: technical, spelling, link, translation;
   - your suggested fix, if you have one.

2. Open a Pull Request, to apply the fix directly.
   - Fork the repo, create a branch (`fix/dpapi-typo`, `trad/en-episode-01`).
   - Make your change.
   - Open a Pull Request describing the change and linking any issue with
     `Fixes #123`.

### Substance rules, important for this wiki

- Never invent a source. Every technical claim must point to a primary source:
  official docs, whitepaper, RFC, regulatory text. Links use markdown reference
  style, with definitions grouped at the bottom of the page.
- French is the source language. A substantive fix should land in French first, then
  be mirrored in English, and vice versa when flagging a mismatch.
- Stay in the spirit of the series: short, developer-focused, no crypto prerequisite,
  with the threat model at the end.
- Runnable example code. Prefer snippets that compile or run, and verified APIs.

### Outline of an episode

Every episode follows the same outline, in this order and with these headings:

1. **Header**: a one-sentence `description:` at the top of the file, the title (an
   image, a colon, the technique), then the line
   `> **CRA & Dev #N** · Series · Reading time: about X min · Platform · Example`.
2. **`## What the CRA requires`**: the exact wording of the point addressed, in
   quotation marks, with its reference in the text: "(Annex I, Part I, point 2
   (l))", "(Article 13(5))". No table of references at the end of the page.
3. **`## The classic trap`**: the mistake we all make, in a few lines.
4. **`## The technique: …`**: what to do, with code or a command, in numbered steps
   (`### 1. …`) if there are several. Two techniques at most (`## Technique 1`,
   `## Technique 2`).
5. **One free section, if it is useful**, specific to the topic: a special case, or
   what the technique does not cover (the threat model).
6. **`## Three things to know`**: three numbered points, no more.
7. **`## Takeaway`**: a single paragraph.
8. **Footer**, after a `---` rule: previous episode, next episode, companion code in
   `examples/NN-topic/`, then the link definitions.

Aim for the minimum the text requires, in about five minutes of reading: anything
beyond that gets one line. Diagrams are SVG files in `images/`, one per language, in
the style of the existing ones. A new episode is also added to the menu
(`mkdocs.yml`, with its translation), to both home pages, to both READMEs and to the
"Next episode" link of the previous episode.

Pages that are not episodes (in-depth articles, case studies) are not bound by this
outline.

### Style

- One topic per contribution. Avoid catch-all PRs.
- Short, explicit commit messages.
- Respect the per-language structure (`docs/fr/`, `docs/en/`) and the page naming
  convention (`CRA-Dev-0X-Topic.md`). A page and its translation share the same path.

By participating, you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
