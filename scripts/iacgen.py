#!/usr/bin/env python3
import csv, os, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "infra.csv"
TF_DIR = ROOT / "terraform"
ANS_DIR = ROOT / "ansible"

def load_csv(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader((line for line in f if not line.strip().startswith("#")))
        for row in reader:
            rows.append(row)
    return rows

def write_terraform(rows):
    TF_DIR.mkdir(exist_ok=True)
    main_tf = TF_DIR / "main.tf"
    outputs_tf = TF_DIR / "outputs.tf"
    variables_tf = TF_DIR / "variables.tf"

    main = [
        'terraform { required_providers { docker = { source = "kreuzwerker/docker", version = "~> 3.0" } } }',
        'provider "docker" {}',
        '',
        '# Network (optional, use default bridge)',
    ]

    for i, r in enumerate(rows):
        name = r["name"].strip()
        port = int(r["port"])
        # image & container
        main += [
            f'resource "docker_image" "{name}" {{',
            '  name = "nginx:stable-alpine"',
            '  keep_locally = true',
            '}',
            f'resource "docker_container" "{name}" {{',
            f'  name  = "{name}"',
            f'  image = docker_image.{name}.latest',
            '  ports {',
            f'    internal = 80',
            f'    external = {port}',
            '  }',
            '  mounts {',
            '    target = "/usr/share/nginx/html/index.html"',
            f'    source = "${{path.module}}/generated/{name}_index.html"',
            '    type   = "bind"',
            '    read_only = false',
            '  }',
            '}',
            ''
        ]
    (TF_DIR / "generated").mkdir(exist_ok=True, parents=True)
    main_tf.write_text("\n".join(main))
    outputs_tf.write_text(f'output "endpoint_{rows[0]["name"]}" {{ value = "http://localhost:{rows[0]["port"]}" }}\n')
    variables_tf.write_text('// reserved for future use\n')

def write_ansible(rows):
    ANS_DIR.mkdir(exist_ok=True)
    inv = ANS_DIR / "inventory.ini"
    site = ANS_DIR / "site.yml"
    tpl_dir = ANS_DIR / "templates"
    tpl_dir.mkdir(exist_ok=True)

    # inventory targets localhost (Docker published port)
    hosts = ["[web]"]
    for r in rows:
        hosts.append(f'localhost ansible_connection=local app_port={r["port"]} app_name={r["name"]}')
    inv.write_text("\n".join(hosts) + "\n")

    site.write_text("""---
- name: Configure local nginx landing page (validate endpoint)
  hosts: web
  gather_facts: false
  tasks:
    - name: Check local endpoint is reachable
      uri:
        url: "http://localhost:{{ app_port }}"
        return_content: yes
      register: res

    - name: Assert landing page contains expected marker
      assert:
        that:
          - "'Hello' in res.content"
        fail_msg: "Landing page content does not contain expected marker"
""")

def write_generated_content(rows):
    gen_dir = TF_DIR / "generated"
    for r in rows:
        name = r["name"].strip()
        msg = r["html_message"].strip()
        (gen_dir / f"{name}_index.html").write_text(f"<html><body><h1>{msg}</h1></body></html>\n")

def main():
    if not DATA.exists():
        print(f"Missing {DATA}", file=sys.stderr)
        sys.exit(1)
    rows = load_csv(DATA)
    if not rows:
        print("No rows in infra.csv", file=sys.stderr)
        sys.exit(1)
    write_terraform(rows)
    write_generated_content(rows)
    write_ansible(rows)
    print("Artifacts generated: terraform/* and ansible/*")

if __name__ == "__main__":
    main()
