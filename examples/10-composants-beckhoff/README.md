# 10 · Croiser les avis Beckhoff avec vos machines

Lit le flux CSAF de Beckhoff publié via CERT@VDE et liste, pour chaque avis, les
machines de l'inventaire qui contiennent un produit touché. Python 3, sans dépendance.

```bash
python3 check_advisories.py inventory.json            # tous les avis
python3 check_advisories.py inventory.json 2025-06-01 # avis mis à jour depuis cette date
```

`inventory.json` associe chaque machine livrée aux noms de produits tels qu'ils
apparaissent dans les avis Beckhoff (par exemple `TF2000-HMI-Server`).

Limite : le rapprochement se fait sur le nom du produit, pas sur la version. Le
résultat est une liste à trier, pas une liste de machines vulnérables.

Article : [CRA & Dev #10](../../docs/fr/CRA-Dev-10-Composants-Beckhoff.md).
