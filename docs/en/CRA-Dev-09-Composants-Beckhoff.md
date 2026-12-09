---
title: "CRA and Beckhoff: tracking TwinCAT advisories"
description: >-
  Beckhoff machine builders: what the CRA requires (Art. 13 and 14) and how to
  track TwinCAT advisories via CERT@VDE and CSAF, with a Python script.
---

# The flaw is in Beckhoff's code, the machine is yours: track your suppliers' advisories

> **CRA & Dev #9** · ["CRA & Dev" series](index.md) · Reading time: about 6 min · Automation, Python ·
> Example: [`examples/09-composants-beckhoff`](https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/09-composants-beckhoff)

A special-purpose machine is often little in-house code and many bought-in parts: a
Beckhoff industrial PC, TwinCAT, an HMI server, sometimes Windows. The day Beckhoff
publishes a vulnerability in TwinCAT, one question comes up:

> who has to act, Beckhoff or us?

## What the CRA requires

The [Cyber Resilience Act][cra] is unambiguous: whoever sells the machine under their
own name is its manufacturer (Article 3, point 13), and is responsible for the whole
machine.

- **Article 13(5)**: when integrating third-party components, the manufacturer
  exercises due diligence so that they do not compromise the cybersecurity of the
  product. Recital 34 adds that vulnerability handling obligations apply to the
  product in its entirety, including all integrated components.
- **Article 13(6)**: if the manufacturer identifies a vulnerability in a component,
  it reports it to whoever maintains that component, and addresses and remediates it
  in its own product.
- **Article 13(7)**: it documents the vulnerabilities it becomes aware of, including
  information provided by third parties, and updates its risk assessment.
- **Article 14**: if a vulnerability is actively exploited, the manufacturer notifies
  it to the CSIRT designated as coordinator and to ENISA, through the single
  reporting platform, with an early warning within 24 hours.

Beckhoff remains the manufacturer of its own products: it fixes TwinCAT and publishes
the advisory. But its fix does not reach machines already delivered by itself. That
is your job.

For machines placed on the market before 11 December 2027, only the Article 14
reporting obligation already applies, since 11 September 2026 (Article 69(3)). The
Article 13 obligations apply to machines placed on the market after that date, or
substantially modified (Article 69(2)). Monitoring, however, is the same for the
whole fleet.

```mermaid
flowchart LR
  B["Beckhoff<br/><i>fixes, publishes the advisory</i>"] --> C["CERT@VDE<br/>RSS · CSAF"]
  C --> F["You, machine manufacturer<br/><i>triage, fix, inform</i>"]
  F --> U["Your customers<br/><i>machines in operation</i>"]
  F -. "flaw found on your side<br/>(Art. 13(6))" .-> B
```

## The classic trap

- "Beckhoff takes care of it." Beckhoff fixes its product, not your installed base.
- Nobody knows which TwinCAT version runs on the machine delivered three years ago:
  every machine is unique, and the inventory stayed in the commissioning engineer's
  head.
- You wait for a customer to ask.

## The technique: inventory, subscription, triage

### 1. Keep an inventory of every machine delivered

This is the foundation, and the spirit of the software bill of materials (SBOM) in
Annex I, Part II, point 1: for each machine, its components and their versions. One
line per machine is enough to start:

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

Beckhoff does not publish an SBOM for TwinCAT or its industrial PCs: neither its
[regulations page][bk-reg] nor its [security advisories page][bk-adv] mentions one.
Ask for it, together with how long your versions will receive security fixes.

For the software you develop yourself, [episode 5](CRA-Dev-05-SBOM-DTRACK.md) shows
how to monitor its SBOM with Dependency-Track. Here, the subject is bought-in
components, with no SBOM from the supplier.

### 2. Subscribe to advisories, in the right place

Beckhoff publishes its security advisories with [CERT@VDE][certvde], the platform
where several automation vendors publish theirs. Two ways to follow them:

- **an RSS feed**, to be notified: the [CERT@VDE Beckhoff feed][rss-bk]. The
  [list of feeds][rss-all] also covers the other vendors in your control cabinet;
- **a CSAF feed**, to automate: advisories in a standard JSON format, readable by a
  script. Its entry point is Beckhoff's [`provider-metadata.json`][csaf-meta] file,
  which also gives the contact of its security team,
  `product-securityincident@beckhoff.com`.

### 3. Match advisories against the inventory

The [example][ex] script reads Beckhoff's CSAF feed, opens each advisory and looks
for the affected products (`known_affected`, `first_affected`, `last_affected`) in
the inventory. Plain Python, no dependencies:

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

The script prints in French ("Machines à trier" means "machines to triage"):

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

Matching is on the product name, not the version: the script says "to triage", not
"vulnerable". Advisories give the affected version ranges
(`vers:semver/>=1.0.0|<3.1.0.2365`), to compare by hand or to automate later.

### 4. Triage each advisory, and keep a record

For each machine the script reports:

1. **Is the installed version in the affected range?**
2. **Is the flaw reachable on this machine?** Exposed port, enabled feature, local
   access only: the TcRouter advisory, for example, assumes an attacker already
   logged on locally to the PC, and the HMI Server advisory an attacker with high
   privileges.
3. **How do you deliver the fix?** Remote update, scheduled site visit, or a
   workaround in the meantime.
4. **Do you need to inform the customer?** And, if the flaw is actively exploited,
   report it within 24 hours (Article 14).

Write down the decision and its date: that is the documentation Article 13(7) asks
for. The VEX format from [episode 1](CRA-Dev-01-SBOM-VEX.md) is made for exactly
this.

## Threat model: what monitoring does not cover

- **Other suppliers**: Windows on the industrial PC, the remote maintenance router,
  the drives, your own PLC code. Each has its own advisory channel, to add to the
  inventory.
- **Versions**: the script stops at the product name; comparing ranges is still to
  do.
- **Delay**: a published advisory is not a flaw fixed in the field. Without a way to
  update delivered machines, monitoring only tells you that you are exposed.
- **Unpublished flaws**: the feed only shows what Beckhoff has already announced.

## Three things to know

1. **You are the manufacturer of the machine**, even if almost everything comes from
   Beckhoff. The CRA does not shift your responsibility to your suppliers.
2. **Monitoring starts with the inventory.** An advisory is useless if you do not
   know which machines carry the affected version.
3. **The CRA only covers machines made available on the EU market** (Article 2). A
   machine sold only in Switzerland is out of scope, but the good practice is the
   same.

## Key takeaway

Beckhoff publishes its vulnerabilities cleanly, in a machine-readable format. Three
things are left to you: know what runs in each delivered machine, read advisories
as they come, and decide for each one, in writing, what you do at your customers'
sites.

[cra]: https://eur-lex.europa.eu/eli/reg/2024/2847/oj?locale=en
[bk-reg]: https://www.beckhoff.com/en-en/cybersecurity/regulations-and-standards/
[bk-adv]: https://infosys.beckhoff.com/content/1033/ipc_security/216172783089841163.html
[certvde]: https://certvde.com/en/
[rss-bk]: https://cert.vde.com/en/advisories/vendor/beckhoff/feeds/rss/
[rss-all]: https://www.certvde.com/en/service/rss-feeds/
[csaf-meta]: https://beckhoff.csaf-tp.certvde.com/.well-known/csaf/provider-metadata.json
[ex]: https://github.com/ADNTIO/cra-dev-wiki/tree/main/examples/09-composants-beckhoff
