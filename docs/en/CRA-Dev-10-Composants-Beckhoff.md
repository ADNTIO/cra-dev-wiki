---
title: "CRA and Beckhoff: tracking TwinCAT advisories"
description: >-
  Beckhoff machine builders: what the CRA requires from you and how to track
  TwinCAT advisories via CERT@VDE and CSAF, with a Python script.
---

# The component comes from Beckhoff, the machine is yours: track your suppliers' advisories

> **CRA & Dev #10** · ["CRA & Dev" series](index.md) · Reading time: about 7 min · Automation, Python ·
> Example: [`examples/10-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff)

You build special-purpose machines. In the control cabinet: a Beckhoff industrial
PC, TwinCAT, an HMI server, a remote maintenance router. Your know-how is the
process, the mechanics and the PLC program. The rest, you buy.

One day, Beckhoff publishes a security advisory on TwinCAT. In engineering and in
after-sales service, the same question comes up:

> is it up to Beckhoff, or up to us?

## What the CRA changes for you

### Your machine is covered

The [Cyber Resilience Act][cra] (CRA) is the European regulation on product
cybersecurity. If your machine contains a PC or a PLC connected to a network, the
plant network, a SCADA system or a remote maintenance router, it is covered.

Two frequent questions:

- **"It's a one-off machine."** The CRA also applies to one-off machines, not only
  to series production. A machine designed for one specific business customer may,
  however, be a "tailor-made" product: by explicit agreement with that customer, you
  may deviate from two requirements only, the secure by default configuration and
  free security updates. Everything else applies.
- **"We already have the CE marking for machinery."** The two regulations add up.
  They do overlap, though: the work done for the CRA helps cover the cybersecurity
  requirements of the Machinery Regulation.

### You are the manufacturer

You sell the machine under your own name: for the CRA, you are its manufacturer,
bought-in components included. In practice:

- **Check what you integrate**: a bought-in component must not weaken the
  machine's security.
- **Track vulnerabilities across the whole machine**, TwinCAT included, and keep a
  written record of what you decide.
- **Tell the supplier** if you find a flaw in their component yourself, and fix it
  in your machine.
- **Keep this up for the machine's expected lifetime**, five years at least.
- **Alert the authorities if a flaw is being exploited** by attackers: a first
  alert within 24 hours, then a follow-up. And inform the affected customers.

A machine often runs for fifteen or twenty years. The end-of-support date of your
TwinCAT version therefore concerns you directly.

### What about machines already delivered?

For machines delivered before 11 December 2027, only one obligation already
applies: alerting the authorities if a flaw is being exploited. The rest applies to
machines delivered after that date, or substantially modified. Monitoring, however,
works the same way for the whole fleet.

### Who does what

Beckhoff fixes TwinCAT and publishes the advisory. But its fix does not reach the
machines you delivered by itself.

**Case 1: Beckhoff publishes an advisory.**

```mermaid
flowchart LR
  B1["Beckhoff<br/><i>fixes, publishes</i>"] --> C1["CERT@VDE<br/><i>distributes the advisory</i>"]
  C1 --> F1["You<br/><i>check each machine,<br/>decide, record</i>"]
  F1 --> U1["Customers<br/><i>update<br/>or workaround</i>"]
  F1 -->|"if exploited:<br/>alert within 24 h"| S1["Authorities<br/><i>CSIRT, ENISA</i>"]
```

If the advisory concerns an actively exploited flaw, and it is exploitable on your
machines, you notify it too: Beckhoff notifies for its component, you for your
machine.

**Case 2: you find the flaw in a Beckhoff component.**

```mermaid
flowchart TB
  F2["You"] -->|"tell"| B2["Beckhoff"]
  F2 -->|"if exploited:<br/>alert within 24 h"| S2["Authorities<br/><i>national CSIRT, ENISA</i>"]
  F2 -->|"if exploited:<br/>inform"| U2["Affected customers"]
```

## The classic trap

- "Beckhoff takes care of it." Beckhoff fixes its product, not your installed base.
- "The machine has been accepted, it's the customer's problem now." The customer
  operates it, but you remain the manufacturer for the whole support period.
- Nobody knows which TwinCAT version runs on the machine delivered three years ago:
  that information stayed in the commissioning engineer's head.

## The technique: inventory, subscription, triage

### 1. Complete the machine file

Each machine file already holds the electrical drawings and the parts list. Add the
software versions: TwinCAT build, operating system (Windows or TwinCAT/BSD),
installed TwinCAT functions (TF order numbers), firmware of network devices. This
is the basis of the software bill of materials, or SBOM, that the CRA requires.
Record these versions at commissioning, and update them at every service visit.

One line per machine is enough to start:

```json
{
  "M-2024-017": ["TwinCAT 3.1 driver", "TwinCAT 3.1 4026"],
  "M-2025-003": ["TwinCAT 3.1 4024", "TF2000-HMI-Server"],
  "M-2026-011": ["TwinCAT/BSD"]
}
```

Record products under the name Beckhoff uses in its advisories, order number
included: the HMI server advisory says `TF2000-HMI-Server`, not "TwinCAT 3 HMI
Server".

We found no SBOM for TwinCAT or Beckhoff's industrial PCs: neither its
[regulations page][bk-reg] nor its [security advisories page][bk-adv] mentioned one
in December 2026. Ask for it, together with how long your versions will receive
security fixes: that is what lets you set your own support period.

For the software you develop yourself, [episode 5](CRA-Dev-05-SBOM-DTRACK.md) shows
how to monitor its SBOM with Dependency-Track.

### 2. Subscribe to advisories

Beckhoff publishes its security advisories with [CERT@VDE][certvde], the platform
where several automation vendors publish theirs.

- **To start, the RSS feed**: the [CERT@VDE Beckhoff feed][rss-bk], in an RSS reader
  or as an e-mail alert. The [list of feeds][rss-all] also covers the other vendors
  in your control cabinet.
- **To automate, the CSAF feed**: the same advisories in a standard format,
  readable by a script. The entry point is Beckhoff's
  [`provider-metadata.json`][csaf-meta] file, which also gives the contact of its
  security team: `product-securityincident@beckhoff.com`.

### 3. Match advisories against your machines

The [example][ex] script reads Beckhoff's advisories and looks for the affected
products in your inventory. Plain Python, no dependencies:

```bash
python3 check_advisories.py inventory.json 2025-06-01
```

Output as of 9 December 2026; it changes with every new or updated advisory. The
script prints in French ("Machines à trier" means "machines to triage"):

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

The script compares product names, not versions: it says "to triage", not
"vulnerable". Each advisory gives the affected versions, to compare with your
machine file.

### 4. Triage each advisory, and keep a record

For each machine the script reports:

1. **Is the installed version affected?** The machine file answers.
2. **Is the flaw reachable on this machine?** Isolated machine or connected to the
   plant network, function installed or not, on-site access only: the TcRouter
   advisory, for example, requires local access to the PC, but an unprivileged
   account or process is enough to take full control of it; the HMI Server
   advisory, for its part, requires an attacker with high privileges.
3. **How do you deliver the fix?** On a machine in production, updating TwinCAT
   usually requires a planned stop and a test of the machine's functions,
   sometimes a new acceptance with the customer. Plan it with them, and offer an
   interim measure: isolate the machine from the network, disable the affected
   service.
4. **Do you need to inform the customer?** And, if the flaw is being exploited,
   alert the authorities within 24 hours.

Write down the decision and its date in the machine file: that is the written
record the CRA asks for. The VEX format from [episode 1](CRA-Dev-01-SBOM-VEX.md) is
made for exactly this.

## Threat model: what monitoring does not cover

- **Other suppliers**: Windows on the industrial PC, the remote maintenance router,
  the drives, your own PLC program. Each publishes its advisories elsewhere, to add
  to the inventory.
- **Versions**: the script stops at the product name; comparing versions is still
  to do.
- **Delay**: a published advisory is not a flaw fixed in the field. Without a way to
  reach delivered machines, remotely or on site, monitoring tells you that you are
  exposed, but not how to fix it.
- **Unpublished flaws**: the feed only shows what Beckhoff has already announced.

## Three things to know

1. **You are the manufacturer of the machine**, even a one-off, even if almost
   everything comes from Beckhoff. The CRA does not shift your responsibility to
   your suppliers.
2. **Monitoring starts with the machine file.** An advisory is useless if you do not
   know which machines carry the affected version.
3. **The CRA only covers machines sold in the EU.** A machine sold only in
   Switzerland is out of scope, but the good practice is the same.

## Key takeaway

Beckhoff publishes its security advisories in a standard, machine-readable format.
Three things are left to you: record in each machine file what runs in the cabinet, read
advisories as they come, and decide for each one, in writing, what you do at your
customers' sites.

## The texts, for further reading

| What the article says | Where it is in the CRA |
| --- | --- |
| Your machine is covered | Article 2(1) |
| Even a one-off machine | Recital 38 |
| Tailor-made machine: two possible deviations | Annex I, Part I, point 2(b), and Part II, point 8; Recital 64 |
| Link with the Machinery Regulation (EU) 2023/1230 | Recital 53 (sections 1.1.9 and 1.2.1 of its Annex III) |
| You are the manufacturer | Article 3, point 13 |
| Check bought-in components | Article 13(5) and recital 34 |
| Tell the supplier | Article 13(6) |
| Keep a written record | Article 13(7) |
| Support period, five years at least | Article 13(8) |
| Alert the authorities, inform customers | Article 14(1), (2) and (8) |
| Exploited flaw in a component: you notify too | Article 14(1); [Commission FAQ][faq], reporting obligations |
| Machines already delivered | Article 69(2) and (3) |
| Only machines sold in the EU | Article 2 |
| SBOM | Annex I, Part II, point 1 |

---

*Previous episode: [Who did what, and when? Logging security
activity](CRA-Dev-09-Security-Logs.md).*

*Companion code, in [`examples/10-composants-beckhoff`][ex]: the script that matches
Beckhoff's CSAF advisories against an inventory of machines. The example's README is
in French.*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=en
[faq]: https://digital-strategy.ec.europa.eu/en/library/cyber-resilience-act-implementation-frequently-asked-questions
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/216172783089841163.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://cert.vde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://www.certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff
