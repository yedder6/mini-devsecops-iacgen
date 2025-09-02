Mini DevSecOps – IaC Demo 🚀
🌍 Contexte

Ce projet est une démonstration pratique de la mise en place d’un mini pipeline DevSecOps en local.
L’objectif est de montrer comment on peut partir d’une simple description d’infrastructure (un fichier CSV) et générer automatiquement :

du code Terraform pour provisionner un service (ici un conteneur Nginx)

des scripts Ansible pour le configurer et valider son état

une pipeline CI/CD GitHub Actions qui fait des vérifications automatiques (lint, sécurité, etc.)

C’est un projet simple, mais qui illustre bien la philosophie DevSecOps : Automatiser, Sécuriser, Vérifier.

⚙️ Prérequis

Terraform
 ≥ 1.0

Ansible
 ≥ 2.9

Docker

Python ≥ 3.8 (avec pandas)

🚀 Utilisation
1. Décrire l’infrastructure

Édite data/infra.csv :

name,port,html_message
web-frontend,8088,"Hello from Yahya – DevSecOps demo!"

2. Générer le code IaC
python3 scripts/iacgen.py


👉 Cela crée automatiquement les fichiers Terraform et Ansible.

3. Provisionner avec Terraform
cd terraform
terraform init
terraform apply -auto-approve

4. Vérifier avec Ansible
cd ../ansible
ansible-playbook -i inventory.ini site.yml


Tu peux aussi personnaliser la page Nginx :

ansible-playbook -i inventory.ini customize.yml \
  --extra-vars 'landing_msg="Hello from Yahya – v2!"'

5. Tester manuellement
curl -s http://localhost:8088

✅ Exemple de résultat

Une fois déployé et configuré, ton navigateur ou curl renverra :

<html><body><h1>Hello from Yahya – DevSecOps demo!</h1></body></html>


Et Ansible confirmera :

ok: [localhost] => {
  "msg": "All assertions passed"
}

🔒 CI/CD (GitHub Actions)

Le projet inclut une pipeline CI (dans .github/workflows/ci.yml) qui :

Vérifie la syntaxe Terraform (terraform fmt, terraform validate)

Analyse le code Ansible (ansible-lint)

Lance un scan de sécurité Python (bandit)

👉 À chaque push, GitHub valide automatiquement la qualité et la sécurité du code.

💡 Idées d’amélioration

Ajouter un 2ème service (api,8090,"Backend demo") dans le CSV

Intégrer un scanner comme tfsec ou trivy

Pousser une image Docker custom avec ta page directement intégrée

👨‍💻 Auteur

Projet réalisé par Yahya Hasnaoui dans le cadre de sa préparation DevSecOps.
Le but est de progresser et de montrer des compétences concrètes en Terraform, Ansible et CI/CD.
