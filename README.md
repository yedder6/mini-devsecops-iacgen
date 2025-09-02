# mini-devsecops-iacgen

Petit projet **DevSecOps** basé sur mon CV : génération d'Infrastructure-as-Code à partir d'un fichier CSV,
puis déploiement et configuration via **Terraform (provider docker)** + **Ansible**. Le tout avec une CI simple.

## Objectifs pédagogiques
- Automatiser la génération de Terraform/Ansible depuis une description haut-niveau (`infra.csv`).
- Déployer une stack Nginx conteneurisée et la configurer via Ansible.
- Intégrer des contrôles qualité & sécurité dans la CI (fmt/validate, ansible-lint, bandit...).
- Montrer un workflow IaC -> Config Mgmt aligné DevSecOps.

## Architecture
```
infra.csv  ->  scripts/iacgen.py  ->  terraform/ (docker nginx) + ansible/ (inventory + playbook)
                                     |
                                     +--> GitHub Actions: lint + validate + (optionnel) scan
```

## Prérequis
- Python 3.10+
- Docker
- Terraform 1.4+
- Ansible 2.15+
- (Optionnels CI locaux) tflint, ansible-lint, bandit, trivy

## Démarrage rapide
```bash
# 1) Générer les artefacts IaC depuis infra.csv
python3 scripts/iacgen.py

# 2) Terraform: provisionner le conteneur Nginx
cd terraform && terraform init && terraform fmt && terraform validate && terraform apply -auto-approve

# 3) Ansible: configurer la page d'accueil Nginx
cd ../ansible && ansible-playbook site.yml -i inventory.ini

# 4) Tester
curl http://localhost:8080
```

## Nettoyage
```bash
cd terraform && terraform destroy -auto-approve
```

## CI (GitHub Actions)
Le workflow `.github/workflows/ci.yml` fait :
- `terraform fmt` + `terraform validate`
- `tflint` (si installé)
- `ansible-lint`
- `bandit` sur le code Python
- (Optionnel) `trivy` pour scanner l'image Nginx publiée

> Les étapes marquées **optionnelles** peuvent être commentées si indisponibles dans l'environnement.

## Licence
MIT
