---
description: >-
  A Swiss manufacturer selling in the EU through a partner remains the manufacturer under the CRA; the partner is an importer and must check the manufacturer's work before selling. Who does what, vulnerability reporting, what to have ready and what to put in the distribution contract.
---

# Swiss manufacturer, European distributor: who does what under the CRA

> **CRA & Dev · Case study** · ["CRA & Dev" series](../index.md) · Reading time: about 3 min ·
> For executives and technical managers

!!! note "Technical information, not legal advice"
    This page summarises the regulation for technical teams and executives. For a
    real case, have your situation checked by a lawyer.

## The case

A Swiss manufacturer sells its controllers in Germany through a German distributor.
It thinks the [Cyber Resilience Act][cra] is its distributor's problem. It is not,
and what is at stake is its own sales channel.

<!-- TODO(Florian): add the link to the LinkedIn post and decide whether the
     practitioners are credited by name. -->
This page sums up a case study published on LinkedIn and the replies of several CRA
practitioners to that discussion.

## Who does what

**The Swiss manufacturer remains the manufacturer.** The CRA applies to products made
available on the EU market (Article 2(1)), whatever the manufacturer's country. The
manufacturer is whoever develops or has the product manufactured and markets it under
its name or trademark (Article 3, point 13). Its tasks: the risk assessment, the
technical documentation, the conformity assessment and vulnerability handling
throughout a support period of at least five years (Article 13(2), (3), (8) and (12)).
It may appoint an authorised representative in the EU, but cannot hand those
obligations over to it (Article 18(2)).

**The European partner is an importer.** Established in the EU, it places on the
market a product bearing the name of a manufacturer established outside the EU
(Article 3, point 16). Before selling it, the importer ensures that the product
complies and that the manufacturer's vulnerability handling processes do too; that
the conformity assessment has been carried out; that the technical documentation
exists; that the product bears the CE marking, with the EU declaration of conformity
and instructions in a language users can easily understand (Article 19(1) and (2);
see also the [Commission's summary][sum]). If it has reason to believe the product
does not comply, it does not place it on the market (Article 19(3)). The
consequence: **a manufacturer that neglects its obligations closes its own sales
channel.**

**Unless the partner sells under its own brand.** An importer or distributor that
places the product on the market under its own name or trademark, or substantially
modifies it, is considered a manufacturer and is subject to Articles 13 and 14
(Article 21). The Swiss manufacturer then becomes its supplier, and the partner must
exercise due diligence on that component (Article 13(5)).

**Reporting stays with the manufacturer.** Since 11 September 2026 (Article 71), the
manufacturer notifies any actively exploited vulnerability and any severe incident:
an early warning within 24 hours, a notification within 72 hours, then a final report
(Article 14(1) to (4)), through the single reporting platform. With no main
establishment in the EU, it notifies the CSIRT of the Member State of its authorised
representative; failing that, of its importer (the one placing the most of its
products on the market); failing that, of its distributor; failing that, where most
of its users are (Article 14(7); see the [ANSSI FAQ][anssi], in French). For its
part, an importer that becomes aware of a vulnerability informs the manufacturer
without undue delay (Article 19(5)).

**In Switzerland, nothing changes for now.** Switzerland is a member of EFTA but not
of the [EEA][efta]: the CRA does not apply to sales in Switzerland, only to those in
the EU. The regulation is marked "Text with EEA relevance": for Norway, Iceland or
Liechtenstein, check whether it has been incorporated into the EEA Agreement. On
25 September 2026, the [Federal Council][cf] instructed the DDPS to draft, by June
2027, a federal cybersecurity act based on the CRA, to be put out for consultation.

## In practice

**What the manufacturer has ready for its importer**

- **A classification it can justify**: default, important (class I or II) or
  critical product, according to its core functionality (Articles 7 and 8,
  Annexes III and IV; [Commission FAQ][faq], section 3).
- **The matching conformity assessment route**: internal control, EU-type
  examination or full quality assurance (Article 32).
- **Evidence of vulnerability handling**: SBOM, single point of contact, coordinated
  vulnerability disclosure policy (Article 13(8) and (17); Annex I, Part II). See
  episodes [1](../CRA-Dev-01-SBOM-VEX.md) and [5](../CRA-Dev-05-SBOM-DTRACK.md).
- **A committed support period**, with its end date stated at the time of purchase
  (Article 13(8) and (19)).
- What the importer checks on the box: CE marking, EU declaration, instructions that
  German users understand, identification number, manufacturer's contact details
  (Article 19(2)).

**What to put in the distribution contract**

- **A named contact on each side** for vulnerabilities and incidents.
- **A set deadline for passing on** vulnerabilities from the importer to the
  manufacturer. The regulation says "without undue delay"; a number avoids arguing
  about it on the day a vulnerability is exploited, with 24 hours for the early
  warning.

The contract organises the hand-over. It does not shift legal responsibility: the
manufacturer's and the importer's obligations come from the regulation (Articles 13,
14 and 19), not from the contract.

!!! info "Practitioners' reading, not the text"
    The regulation says what the importer checks, not how deeply. The practitioners
    who replied to the case expect a consistency check: a plausible classification
    and an assessment route that matches it. Their advice: prepare as a manufacturer
    established in the EU would.

**Conclusion.** For a Swiss SME that wants to sell in the EU, the simplest path is to
comply as a manufacturer rather than look for a workaround.

## Sources

- [Regulation (EU) 2024/2847, consolidated text][cra]: Articles 2, 3, 13, 14, 18,
  19, 21, 32 and 71.
- [The Commission's summary of the CRA][sum], "Importer" section.
- [Commission FAQ on CRA implementation][faq]. Prepared by the Commission services,
  it is not the Commission's official position.
- [Frequently asked questions on the CRA, ANSSI][anssi] (in French).
- [Federal Council press release of 25 September 2026][cf].
- [EFTA: the EEA and relations with the EU][efta].
- For borderline cases between importer, distributor and authorised representative:
  [Commission guidelines on Article 4 of Regulation (EU) 2019/1020][art4]
  (2021/C 100/01).

---

*One technique per episode: [the list of episodes](../index.md).*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/2024-11-20/eng
[sum]: https://digital-strategy.ec.europa.eu/en/policies/cra-summary
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[anssi]: https://cyber.gouv.fr/reglementation/cybersecurite-des-produits/cyber-resilience-act/questions-frequentes-sur-le-cra/
[cf]: https://www.admin.ch/en/newnsb/zX9oNK8tuI-Z
[efta]: https://www.efta.int/eea
[art4]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:52021XC0323(01)
