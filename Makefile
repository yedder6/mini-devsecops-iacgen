SHELL := /bin/bash

.PHONY: generate plan up configure destroy ci

generate:
	python3 scripts/iacgen.py

plan:
	cd terraform && terraform init -upgrade && terraform fmt && terraform validate && terraform plan

up:
	cd terraform && terraform init -upgrade && terraform apply -auto-approve

configure:
	cd ansible && ansible-playbook -i inventory.ini site.yml

destroy:
	cd terraform && terraform destroy -auto-approve

ci:
	terraform -version && ansible --version || true
	cd terraform && terraform fmt -check && terraform validate
	which tflint >/dev/null 2>&1 && (cd terraform && tflint) || echo 'tflint non installé - étape ignorée'
	which ansible-lint >/dev/null 2>&1 && (cd ansible && ansible-lint) || echo 'ansible-lint non installé - étape ignorée'
	which bandit >/dev/null 2>&1 && bandit -r scripts || echo 'bandit non installé - étape ignorée'
