---
description: >-
  The CRA & Dev series: the Cyber Resilience Act (Regulation (EU) 2024/2847) turned into engineering practice — SBOM and VEX, binary signing, encrypted secrets, data integrity, firmware updates over LoRaWAN, risk assessment, authenticated Modbus, security logging — with runnable code in Rust, Python, .NET and C.
---

# "CRA & Dev" series

Short articles, readable in a few minutes, with one development technique each time,
to help developers secure their software and move toward the requirements of the
Cyber Resilience Act (Regulation (EU) 2024/2847).


Who it's for: developers, with no cryptography background required. Each episode
starts from a concrete need, gives an applicable technique with code (Rust, Python,
.NET, C), and ends with the threat model, meaning what the technique protects and what
it does not.

## Episodes

| # | Title | CRA requirement | Annex I ref. | Platform |
| --- | --- | --- | --- | --- |
| 01 | [You can't fix what you don't know you're running: SBOM and VEX](CRA-Dev-01-SBOM-VEX.md) | Vulnerability handling, SBOM | Part II, point 1 | CI, cross-platform |
| 02 | [An unsigned .exe is a parcel with no sender: sign your binaries](CRA-Dev-02-Authenticode.md) | Integrity and secure updates | Part I, point 2, (c) and (f) | Windows |
| 03 | [Never store a secret in plaintext again: Windows DPAPI](CRA-Dev-03-DPAPI.md) | Confidentiality, encryption at rest | Part I, point 2, (e) | Windows |
| 04 | [Trust, but verify: sign your data](CRA-Dev-04-Integrite.md) | Data integrity | Part I, point 2, (f) | Cross-platform |
| 05 | [Generating an SBOM is not enough: monitor it with Dependency-Track](CRA-Dev-05-SBOM-DTRACK.md) | Vulnerability handling, continuous monitoring | Part II, point 1 | CI, cross-platform |
| 06 | [A thousand fragments, one signature: updating firmware over LoRaWAN](CRA-Dev-06-FUOTA-LoRaWAN.md) | Security updates, secure distribution | Part I, point 2, (c); Part II, point 7 | Embedded, LoRaWAN |
| 07 | [Assessing the cybersecurity risks of a product](CRA-Dev-07-Evaluation-Risques.md) | Cybersecurity risk assessment | Part I, point 1; Article 13 | All platforms |
| 08 | [Modbus never asks "who is there?": mutual TLS and roles](CRA-Dev-08-Modbus-TLS.md) | Protection from unauthorised access | Part I, point 2, (d) | Industrial, Modbus |
| 09 | [Who did what, and when? Logging security activity](CRA-Dev-09-Security-Logs.md) | Logging and monitoring of internal activity | Part I, point 2, (l) | Cross-platform |
| 10 | [The component comes from Beckhoff, the machine is yours: track your suppliers' advisories](CRA-Dev-10-Composants-Beckhoff.md) | Vulnerability handling, third-party components | Part II, point 1 | Automation, Python |


The list will grow with each episode.

The references point to Annex I of [Regulation (EU) 2024/2847][cra]. Its Part I lists
the product cybersecurity requirements (points a to m); its Part II covers
vulnerability handling.

In-depth article, a long and sourced version for going deeper:
[DPAPI in detail](ressources/DPAPI-Article-de-fond.md).

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=en
