---
title: "CRA and Beckhoff: tracking TwinCAT advisories"
description: >-
  PLC programmer at a machine builder: what the CRA requires when you integrate
  Beckhoff components, and how to track TwinCAT advisories via CERT@VDE and CSAF,
  with a Python script.
---

# Beckhoff fixes TwinCAT, not your machines: track your suppliers' advisories

> **CRA & Dev #10** · ["CRA & Dev" series](index.md) · Reading time: about 7 min · Automation, Python ·
> Example: [`examples/10-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/10-composants-beckhoff)

## What the CRA requires

You program the PLCs of a special-purpose machine builder. In the control cabinet: a
Beckhoff industrial PC, TwinCAT, an HMI server, a remote maintenance router. One
day, Beckhoff publishes a security advisory on TwinCAT, and the same question comes
up in engineering and in after-sales service: is it up to Beckhoff, or up to us?

For the [Cyber Resilience Act][cra], it is up to your company. A machine sold in the
EU is covered as soon as its PC or PLC can be connected, directly or not, to a
network or to another device: the plant network, a SCADA system, a remote
maintenance router, but also the programming PC plugged in for a service visit
(Article 2(1)). You sell it under your own name: you are its manufacturer,
bought-in components included (Article 3, point 13). The regulation requires you
to:

- **check what you integrate**: a bought-in component must not weaken the machine's
  security (Article 13(5));
- **track and handle vulnerabilities across the whole machine**, TwinCAT included
  (Article 13(8)), and keep a written record of what you decide (paragraph 7);
- **tell the supplier** if you find a flaw in their component yourself, and handle
  it on your machine: an interim measure, then their fix (Article 13(6));
- **keep this up for a support period** of five years at least (Article 13(8));
- **notify an actively exploited vulnerability or a severe incident**: early
  warning within 24 hours, notification within 72 hours, then a final report, and
  inform the affected customers (Article 14(1) to (4) and (8)).

The notification is made on the single reporting platform of ENISA, the European
cybersecurity agency. It passes it on to the national incident response team
(CSIRT): in France, ANSSI's CERT-FR ([ANSSI FAQ][anssi], in French). A machine
builder established outside the EU reports to the country of its authorised
representative, failing that of its importer (Article 14(7)). Register before you
need it.

For machines placed on the market before 11 December 2027, only the notification
applies, since 11 September 2026. The rest applies to machines delivered after that
date, or substantially modified: a retrofit that changes the machine's security or
its intended purpose is one (Article 69(2) and (3); Article 3, point 30). The
inventory, however, is useful right now: without it, there is no way to say within
24 hours whether an exploited flaw affects your machines.

![Case 1, Beckhoff publishes an advisory: Beckhoff fixes and publishes, CERT@VDE distributes, you check each machine, decide and record, then you deliver the fix or an interim measure to your customers, installed at a planned stop; if the flaw is exploited on your machines, you alert the authorities within 24 hours and inform the affected customers. Case 2, you find the flaw: you tell Beckhoff in every case and, if the flaw is exploited, you alert the authorities within 24 hours and inform the affected customers.](images/beckhoff-qui-fait-quoi.svg)

If Beckhoff's advisory concerns an actively exploited flaw, and it is exploitable on
your machines, you notify it too: Beckhoff notifies for its component, you for your
machine. If it is not exploitable on your machines, you do not have to notify it
(Article 14(1); [Commission FAQ][faq]).

## The classic trap

Three traps, among machine builders:

- "Beckhoff takes care of it." Beckhoff fixes TwinCAT and publishes the advisory,
  but its fix does not reach the machines you delivered by itself.
- "The machine has been accepted, it's the customer's problem now." The customer
  operates it, but you remain the manufacturer for the whole support period.
- "We'll check which version is running when we need to." Three years after
  delivery, nobody knows any more: that information stayed in the commissioning
  engineer's head.

Another PLC vendor has shown what this costs. Between November 2023 and January
2024, attackers took over at least 75 Unitronics PLCs, 34 of them in water systems
in the United States: they were reachable from the internet, with the default
password or no password. The attackers erased the program and loaded their own,
empty one: the installations stopped working as intended. These PLCs are sometimes
resold under other brands ([CISA advisory][cisa]): to know that such an alert
concerns you, you need to know what is in your control cabinets.

To our knowledge, in December 2026, no Beckhoff advisory reports an attack of this
kind, but its advisories describe what would make one possible. A crafted network
packet was enough to stop a TwinCAT controller using the Profinet driver, with no
password, until it was restarted ([VDE-2019-019][vde-pn]). More recently, an
authenticated user could run their own commands on an industrial PC, remotely,
through the Device Manager web interface ([VDE-2025-092][vde-dm]). Both flaws are
fixed: you still need to know which delivered machines carry the affected version.

## The technique: inventory, subscription, triage

The minimum takes two steps, with nothing to program: the versions in the machine
file (step 1) and the RSS feed (step 2). The script in step 3 automates the matching
as the fleet grows.

### 1. Complete the machine file

Each machine file already holds the electrical drawings and the parts list. Add the
software versions, recorded at commissioning and updated at every service visit. A
fictional example:

| Machine M-2025-003 | Version recorded on 14 March 2025 |
| --- | --- |
| Operating system | Windows 10 IoT Enterprise LTSC 2021 |
| TwinCAT 3.1 | build 4024.56 |
| TwinCAT functions | TF2000-HMI-Server 1.12.760.59 |
| Remote maintenance router | firmware 7.2.1 |

This is the basis of the software bill of materials, or SBOM, that the CRA requires
(Annex I, Part II, point 1).

For the script in step 3, the same information fits on one line per machine:

```json
{
  "M-2024-017": ["TwinCAT 3.1 driver", "TwinCAT 3.1 4026"],
  "M-2025-003": ["TwinCAT 3.1 4024", "TF2000-HMI-Server"],
  "M-2026-011": ["TwinCAT/BSD"]
}
```

Record products under the name Beckhoff uses in its advisories, order number
included: the HMI server advisory says `TF2000-HMI-Server`, not "TwinCAT 3 HMI
Server", and the TcRouter advisory lists TwinCAT's drivers under
`TwinCAT 3.1 driver`.

We found no SBOM for TwinCAT or Beckhoff's industrial PCs: neither its
[regulations page][bk-reg] nor its [security advisories page][bk-adv] mentioned one
in December 2026. The regulation does not oblige a manufacturer to hand its SBOM to
its customers (Annex II, point 9), but nothing stops you from asking your Beckhoff
contact for it, together with how long your versions will receive security fixes.

For the software you develop yourself, [episode 5](CRA-Dev-05-SBOM-DTRACK.md) shows
how to monitor its SBOM with Dependency-Track.

### 2. Subscribe to advisories

Beckhoff publishes its security advisories with [CERT@VDE][certvde], the platform
where several automation vendors publish theirs.

- **The minimum, in ten minutes: the RSS feed.** Add the
  [CERT@VDE Beckhoff feed][rss-bk] to an RSS reader or an e-mail alert. The
  [list of feeds][rss-all] also covers the other vendors in your control cabinet.
- **To automate: the CSAF feed.** CSAF is the standard format for security
  advisories, made to be read by a program: the same advisories, with the affected
  products and versions. The entry point is Beckhoff's
  [`provider-metadata.json`][csaf-meta] file, which also gives the contact of its
  security team: `product-securityincident@beckhoff.com`.

### 3. Match advisories against your machines

The [example][ex] script reads Beckhoff's advisories and looks for the affected
products in your inventory. Plain Python, no dependencies. The optional date limits
the output to advisories published or updated since that day:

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

1. **Is the installed version affected?** The machine file answers, if the versions
   are in it.
2. **Is the flaw reachable on this machine?** Look at three things: is the machine
   isolated or connected to the plant network, is the affected function installed,
   what access does the attack require. The TcRouter advisory requires local access
   to the PC, but an unprivileged account is then enough to take full control of
   it. The HMI Server advisory requires an attacker who already has high
   privileges.
3. **How do you deliver the fix?** It is up to you to make it available, without
   delay and free of charge (Annex I, Part II, point 8). Installation is planned
   with the customer: on a machine in production, updating TwinCAT usually requires
   a planned stop and a test of the machine's functions, sometimes a new
   acceptance. In the meantime, offer an interim measure: isolate the machine from
   the network, disable the affected service.
4. **What do you tell the customer?** A fix is delivered with a message saying what
   to do (Annex I, Part II, point 8). If the flaw is being exploited, you inform
   the affected customers and you notify within 24 hours (Article 14).

Write down the decision and its date in the machine file: that is the written
record the CRA asks for. The VEX format, a file that says for each flaw whether
your product is affected, is made for exactly this: see
[episode 1](CRA-Dev-01-SBOM-VEX.md).

## What monitoring does not cover

- **Other suppliers**: Windows on the industrial PC, the remote maintenance router,
  the drives, your own PLC program. Each publishes its advisories elsewhere, to add
  to the inventory.
- **Mistyped names**: a product recorded under a name other than the advisory's
  never shows up, and the script reports nothing.
- **Versions**: the script stops at the product name. CSAF advisories do give the
  affected versions in a form a program can read: the comparison can be automated.
- **Delay**: a published advisory is not a flaw fixed in the field. Without a way to
  reach delivered machines, remotely or on site, monitoring tells you that you are
  exposed, but not how to fix it.
- **Unpublished flaws**: the feed only shows what Beckhoff has already announced.

## Three things to know

1. **Five years is a floor, not the rule.** The support period must reflect the
   expected time in use, and a machine often runs for fifteen or twenty years. You
   are not bound to match that duration, but you must justify yours in writing, in
   the technical documentation. The support period of your components, TwinCAT
   included, is one of the criteria (Article 13(8); [Commission FAQ][faq]).
2. **A one-off machine is covered too**: the requirements apply to each product,
   whether made as a single unit or in series (Recital 38). If it is tailor-made
   for a business customer, you may, by explicit agreement with them, deviate from
   two requirements only: the secure by default configuration and free security
   updates (Annex I, Part I, point 2(b), and Part II, point 8).
3. **The CE marking for machinery is not enough.** The CRA and the Machinery
   Regulation (EU) 2023/1230 add up, each with its own conformity assessment. The
   work done for the CRA can serve the cybersecurity requirements of the Machinery
   Regulation, provided you demonstrate it (Recital 53; [Commission FAQ][faq]).

## Takeaway

Beckhoff publishes its security advisories in a standard, machine-readable format.
That leaves you four things to do: record in each machine file what runs in the
control cabinet, read the advisories as they come, decide for each one, in writing,
what you do at your customers' sites, and know in advance where to notify within
24 hours.

---

*Previous episode: [Who did what, and when? Logging security
activity](CRA-Dev-09-Security-Logs.md).*

*Companion code, in [`examples/10-composants-beckhoff`][ex]: the script that matches
Beckhoff's CSAF advisories against an inventory of machines. The example's README is
in French.*

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=en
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
