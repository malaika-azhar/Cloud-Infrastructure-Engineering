<div align="center">

# 🐳 Docker Containerization on Azure

**Project 07 — Cloud Infrastructure Engineering**

Docker, Compose, MySQL and Azure Container Registry (Azure CLI)

![Azure](https://img.shields.io/badge/Azure-VM-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-29.1.3-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.4-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Region](https://img.shields.io/badge/Region-indiasouthcentral-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=for-the-badge)

A small Flask app with a MySQL database, packaged with Docker, run with Docker Compose on one Azure VM, and published to Azure Container Registry using the VM's managed identity. The results are backed by screenshots.

### [📑 Open the visual index](Docker-INDEX.md)

</div>

---

## 📑 Table of Contents

1. [At a Glance](#at-a-glance)
2. [Project Background](#project-background)
3. [Environment](#environment)
4. [Project Flow](#project-flow)
5. [Setup — Checks, Network and VM](#setup)
6. [Docker — Install and Build](#docker)
7. [Docker Compose — App and Database](#compose)
8. [Azure Container Registry](#acr)
9. [Testing — Access, Failure and Recovery](#testing)
10. [Cleanup](#cleanup)
11. [Coverage Snapshot](#coverage-snapshot)
12. [Challenges & Fixes](#challenges-fixes)
13. [What I Learned](#what-i-learned)
14. [Skills Demonstrated](#skills-demonstrated)
15. [Screenshot Index](#screenshot-index)
16. [Repo Structure](#repo-structure)

---

<a id="at-a-glance"></a>
## 📊 At a Glance

| 🧩 Modules | 🖼️ Screenshots | 🐳 Containers | 📦 Registry | 🧹 Cleanup |
|:---:|:---:|:---:|:---:|:---:|
| **4** | **37** | **web + db** | **ACR Basic** | **Group deleted and proven** |

---

<a id="project-background"></a>
## 📖 Project Background

An app that works on one machine can fail on another because of different versions and settings. Containers package the app with what it needs. This project builds one image, runs it beside a database, stores the image in a private registry, and then tests what happens when things fail.

- **Module 1 — Docker:** Install Docker, write a Dockerfile, build the image and check its health endpoint.
- **Module 2 — Docker Compose:** Run the app and MySQL together, and keep the data in a named volume.
- **Module 3 — Azure Container Registry:** Push the image with a managed identity, pull it back and run it.
- **Module 4 — Testing:** Public access, database failure, VM restart and blocked SSH.

> [!NOTE]
> Commands that are not visible in any screenshot are marked 📝. They are written from the lab steps, not copied from a capture.

---

<a id="environment"></a>
## 🖧 Environment

| Item | Value |
|---|---|
| **Cloud** | Microsoft Azure (Azure for Students subscription) |
| **Region** | `indiasouthcentral` |
| **Resource Group** | `rg-cie-p07-docker` |
| **Tags** | `project=cie-p07`, `owner=malaika`, `env=lab` |
| **VM** | `vm-cie-p07`, `Standard_B2ls_v2`, Ubuntu 24.04.5 LTS, private IP `10.0.0.4` |
| **NSG** | `nsg-cie-p07`: port 22 from my IP, port 80 from Internet |
| **Docker / Compose** | 29.1.3 / 2.40.3 |
| **Images** | `python:3.12-slim` (base), `mysql:8.4` |
| **Registry** | `acrciep0718221`, Basic, admin user disabled |
| **Work Date** | Dec 22, 2026 |

> [!IMPORTANT]
> Public IP addresses, subscription ID and account details are blurred in the screenshots. Database passwords are in a `.env` file that is not part of this repo.

### 🗺️ Lab Layout

```mermaid
flowchart LR
    U["🌐 Internet"]:::cs -->|"HTTP 80"| NSG["🛡️ nsg-cie-p07"]:::fw
    ME["💻 My IP"]:::cs -->|"SSH 22"| NSG
    NSG --> WEB["🐍 web<br/>Flask + Gunicorn"]:::web
    subgraph VM["🖥️ vm-cie-p07"]
        WEB --> DB["🗄️ db<br/>MySQL 8.4"]:::db
        DB --> VOL["💾 volume dbdata"]:::vol
    end
    WEB <-->|"push / pull"| ACR["📦 acrciep0718221"]:::acr
    classDef cs fill:#2C3E70,stroke:#131B3A,color:#FFFFFF
    classDef fw fill:#943126,stroke:#571C16,color:#FFFFFF
    classDef web fill:#117864,stroke:#083D33,color:#FFFFFF
    classDef db fill:#1A5276,stroke:#0B2E43,color:#FFFFFF
    classDef vol fill:#B9770E,stroke:#6E4409,color:#FFFFFF
    classDef acr fill:#76448A,stroke:#432752,color:#FFFFFF
```
<p align="center"><em>The diagram shows the lab layout, it is not a screenshot. The image push and pull is done by Docker on the VM.</em></p>

---

<a id="project-flow"></a>
## ⏱️ Project Flow

```mermaid
flowchart LR
    A["🔵 Setup"] --> B["🟢 Docker"] --> C["🟠 Compose"] --> D["🟣 ACR"] --> E["🟡 Testing"] --> F["🧹 Cleanup"]
```

---

<a id="setup"></a>
## 🔵 Setup — Checks, Network and VM

**Objective:** Check quota, then create a tagged resource group, firewall rules, an SSH key and the VM.

### Step 1 — Check quota and existing resources ✅

```
az vm list-usage --location indiasouthcentral -o table | grep -iE "CurrentValue|Total Regional vCPUs|Bsv2"
```

<p align="center">
  <img src="Screenshots/ss-01-quota-check.png" alt="Exhibit 1 - Quota check" width="850"><br>
  <em>Exhibit 1 — Regional vCPUs: 2 used of 6. Four resource groups exist before the lab</em>
</p>

<p align="center">
  <img src="Screenshots/ss-02-existing-vm-check.png" alt="Exhibit 2 - Existing VM" width="850"><br>
  <em>Exhibit 2 — The older VM <code>lab-server</code> is deallocated</em>
</p>

### Step 2 — Create the resource group 📝 ✅

```
az group create -n rg-cie-p07-docker --location indiasouthcentral --tags project=cie-p07 owner=malaika env=lab
```

<p align="center">
  <img src="Screenshots/ss-03-resource-group.png" alt="Exhibit 3 - Resource group" width="850"><br>
  <em>Exhibit 3 — <code>Succeeded</code>, with the three tags</em>
</p>

### Step 3 — Prepare the Windows machine ✅

<p align="center">
  <img src="Screenshots/ss-04-powershell-error-cmd-ssh.png" alt="Exhibit 4 - PowerShell error" width="700"><br>
  <em>Exhibit 4 — PowerShell failed to load, so Command Prompt was used. OpenSSH 9.5 is available</em>
</p>

<p align="center">
  <img src="Screenshots/ss-05-dism-error-740.png" alt="Exhibit 5 - DISM error" width="700"><br>
  <em>Exhibit 5 — <code>DISM</code> and <code>sfc</code> need an elevated prompt</em>
</p>

### Step 4 — Allow SSH from my IP and HTTP from the Internet ✅

The rule commands were not captured 📝

<p align="center">
  <img src="Screenshots/ss-06-nsg-rules.png" alt="Exhibit 6 - NSG rules" width="850"><br>
  <em>Exhibit 6 — Port 22 from one address (blurred), port 80 from <code>Internet</code></em>
</p>

### Step 5 — Create an SSH key pair ✅

<p align="center">
  <img src="Screenshots/ss-07-ssh-key.png" alt="Exhibit 7 - SSH key" width="700"><br>
  <em>Exhibit 7 — Key <code>cie_p07</code> created with a passphrase</em>
</p>

### Step 6 — Create the VM with a managed identity ✅

```
az vm create -g rg-cie-p07-docker -n vm-cie-p07 --location indiasouthcentral --image Canonical:ubuntu-24_04-lts:server:latest --size Standard_B2ls_v2 --admin-username azureuser --authentication-type ssh --ssh-key-values "$PUBKEY" --nsg nsg-cie-p07 --public-ip-sku Standard --assign-identity --tags project=cie-p07 owner=malaika env=lab -o none
```

<p align="center">
  <img src="Screenshots/ss-08-vm-created.png" alt="Exhibit 8 - VM created" width="850"><br>
  <em>Exhibit 8 — <code>VM running</code>, identity <code>SystemAssigned</code></em>
</p>

### Step 7 — Connect over SSH ✅

```
ssh -i "%USERPROFILE%\.ssh\cie_p07" azureuser@<VM_PUBLIC_IP>
```

<p align="center">
  <img src="Screenshots/ss-09-ssh-login.png" alt="Exhibit 9 - SSH login" width="850"><br>
  <em>Exhibit 9 — Login succeeded on the second attempt. Ubuntu 24.04.5</em>
</p>

---

<a id="docker"></a>
## 🟢 Module 1 — Docker: Install and Build

**Objective:** Install Docker, build the application image and check that it answers.

### Step 8 — Install Docker and Compose 📝 ✅

```
sudo apt-get update && sudo apt-get install -y docker.io docker-compose-v2
```

<p align="center">
  <img src="Screenshots/ss-10-docker-install.png" alt="Exhibit 10 - Docker install" width="850"><br>
  <em>Exhibit 10 — Packages <code>docker.io</code> and <code>docker-compose-v2</code> set up</em>
</p>

### Step 9 — Verify the installation ✅

```
docker --version
docker compose version
sudo systemctl is-active docker
sudo docker run --rm hello-world
```

<p align="center">
  <img src="Screenshots/ss-11-docker-verify.png" alt="Exhibit 11 - Docker verify" width="850"><br>
  <em>Exhibit 11 — Service <code>active</code> and <code>hello-world</code> ran</em>
</p>

### Step 10 — Write the application and Dockerfile ✅

Files: [`app/`](app/)

<p align="center">
  <img src="Screenshots/ss-12-app-files.png" alt="Exhibit 12 - App files" width="850"><br>
  <em>Exhibit 12 — The image installs requirements first and runs as <code>appuser</code>, not root</em>
</p>

### Step 11 — Build the image 📝 ✅

```
cd ~/app && sudo docker build -t cie-p07-app:v1 .
```

<p align="center">
  <img src="Screenshots/ss-13-image-build.png" alt="Exhibit 13 - Image build" width="850"><br>
  <em>Exhibit 13 — <code>Successfully tagged cie-p07-app:v1</code></em>
</p>

### Step 12 — Check the health endpoint ✅

<p align="center">
  <img src="Screenshots/ss-14-app-health-check.png" alt="Exhibit 14 - Health check" width="850"><br>
  <em>Exhibit 14 — Test container <code>apptest</code> returns <code>200 OK</code> and <code>OK</code></em>
</p>

---

<a id="compose"></a>
## 🟠 Module 2 — Docker Compose: App and Database

**Objective:** Run two containers together and prove that data survives when they are recreated.

### Step 13 — Check the Compose file ✅

<p align="center">
  <img src="Screenshots/ss-15-compose-config.png" alt="Exhibit 15 - Compose check" width="850"><br>
  <em>Exhibit 15 — <code>.env</code> and <code>compose.yaml</code> present, check returns <code>COMPOSE-OK</code></em>
</p>

### Step 14 — Start the app and database 📝 ✅

```
sudo docker compose up -d --wait
sudo docker compose ps
curl -i http://localhost
```

<p align="center">
  <img src="Screenshots/ss-16-compose-running.png" alt="Exhibit 16 - Compose running" width="850"><br>
  <em>Exhibit 16 — <code>db</code> is healthy, the page shows <code>Visits saved in MySQL: 1</code></em>
</p>

### Step 15 — Recreate the containers ✅

```
sudo docker compose down && sudo docker compose up -d --wait
curl http://localhost
```

<p align="center">
  <img src="Screenshots/ss-17-data-persistence.png" alt="Exhibit 17 - Data persistence" width="850"><br>
  <em>Exhibit 17 — The count goes to 2, then 3 after a second recreate. Volume <code>app_dbdata</code> holds the data</em>
</p>

---

<a id="acr"></a>
## 🟣 Module 3 — Azure Container Registry

**Objective:** Store the image in a private registry without saving a registry password.

### Step 16 — Register the provider ✅

The registration command was not captured 📝

<p align="center">
  <img src="Screenshots/ss-18-acr-provider-error.png" alt="Exhibit 18 - Provider error" width="850"><br>
  <em>Exhibit 18 — The first attempt failed with <code>MissingSubscriptionRegistration</code></em>
</p>

```
az provider register -n Microsoft.ContainerRegistry --wait
```

<p align="center">
  <img src="Screenshots/ss-19-acr-provider-registered.png" alt="Exhibit 19 - Provider registered" width="850"><br>
  <em>Exhibit 19 — <code>Microsoft.ContainerRegistry</code> is <code>Registered</code></em>
</p>

### Step 17 — Create the registry 📝 ✅

```
az acr create -g rg-cie-p07-docker -n acrciep0718221 --sku Basic
```

<p align="center">
  <img src="Screenshots/ss-20-acr-created.png" alt="Exhibit 20 - ACR created" width="850"><br>
  <em>Exhibit 20 — Basic, <code>Admin: False</code>, <code>Succeeded</code></em>
</p>

### Step 18 — Give the VM identity the AcrPush role ✅

The assignment command was not captured 📝

<p align="center">
  <img src="Screenshots/ss-21-acrpush-role.png" alt="Exhibit 21 - AcrPush role" width="850"><br>
  <em>Exhibit 21 — Role <code>AcrPush</code></em>
</p>

### Step 19 — Log in to ACR from the VM ✅

<p align="center">
  <img src="Screenshots/ss-22-acr-login-error.png" alt="Exhibit 22 - Login error" width="850"><br>
  <em>Exhibit 22 — The first login could not reach the registry</em>
</p>

```
getent hosts acrciep0718221.azurecr.io; curl -sS -i https://acrciep0718221.azurecr.io/v2/ | head -n 5
```

<p align="center">
  <img src="Screenshots/ss-23-acr-dns-check.png" alt="Exhibit 23 - DNS check" width="850"><br>
  <em>Exhibit 23 — The name resolves and <code>/v2/</code> returns <code>401</code>, so the registry is reachable</em>
</p>

```
sudo az login --identity -o none && sudo az acr login -n acrciep0718221
```

<p align="center">
  <img src="Screenshots/ss-24-acr-login.png" alt="Exhibit 24 - ACR login" width="850"><br>
  <em>Exhibit 24 — <code>Login Succeeded</code></em>
</p>

### Step 20 — Push the image ✅

```
sudo docker tag cie-p07-app:v1 acrciep0718221.azurecr.io/cie-p07-app:v1
sudo docker push acrciep0718221.azurecr.io/cie-p07-app:v1
```

<p align="center">
  <img src="Screenshots/ss-25-acr-push.png" alt="Exhibit 25 - Push" width="850"><br>
  <em>Exhibit 25 — Pushed, digest <code>sha256:74e8c3...</code></em>
</p>

```
az acr repository show-tags -n acrciep0718221 --repository cie-p07-app -o table
```

<p align="center">
  <img src="Screenshots/ss-26-acr-tags.png" alt="Exhibit 26 - Tags" width="850"><br>
  <em>Exhibit 26 — The registry lists tag <code>v1</code></em>
</p>

### Step 21 — Pull it back and run it ✅

```
sudo docker compose down
sudo docker rmi cie-p07-app:v1 acrciep0718221.azurecr.io/cie-p07-app:v1
sudo docker pull acrciep0718221.azurecr.io/cie-p07-app:v1
```

<p align="center">
  <img src="Screenshots/ss-27-acr-pull.png" alt="Exhibit 27 - Pull" width="850"><br>
  <em>Exhibit 27 — Local image deleted, then pulled with the same digest</em>
</p>

```
sed -i 's#image: cie-p07-app:v1#image: acrciep0718221.azurecr.io/cie-p07-app:v1#' compose.yaml
sudo docker compose up -d --wait
sudo docker compose ps
curl -s http://localhost
```

<p align="center">
  <img src="Screenshots/ss-28-acr-run.png" alt="Exhibit 28 - Run from ACR" width="850"><br>
  <em>Exhibit 28 — <code>web</code> runs from the ACR image, count 6</em>
</p>

---

<a id="testing"></a>
## 🟡 Module 4 — Testing: Access, Failure and Recovery

**Objective:** Test the app from outside, break the database, restart the VM and try SSH from another address.

### Step 22 — Open the app from outside the VM ✅

```
curl -i -m 10 http://<VM_PUBLIC_IP>
```

<p align="center">
  <img src="Screenshots/ss-29-public-url.png" alt="Exhibit 29 - Public URL" width="850"><br>
  <em>Exhibit 29 — The VM address (blurred)</em>
</p>

<p align="center">
  <img src="Screenshots/ss-30-public-test.png" alt="Exhibit 30 - Cloud Shell test" width="850"><br>
  <em>Exhibit 30 — <code>200 OK</code> from Cloud Shell, count 8</em>
</p>

<p align="center">
  <img src="Screenshots/ss-31-public-test-pc.png" alt="Exhibit 31 - Windows test" width="700"><br>
  <em>Exhibit 31 — <code>200 OK</code> from my Windows machine, count 10</em>
</p>

### Step 23 — Record the code and Compose file ✅

<p align="center">
  <img src="Screenshots/ss-32-app-code.png" alt="Exhibit 32 - App code" width="850"><br>
  <em>Exhibit 32 — <code>app.py</code> and <code>requirements.txt</code></em>
</p>

<p align="center">
  <img src="Screenshots/ss-33-compose-file.png" alt="Exhibit 33 - Compose file" width="850"><br>
  <em>Exhibit 33 — Passwords come from variables, the database has a health check</em>
</p>

### Step 24 — Stop the database ✅

```
sudo docker compose stop db
curl -i -s -m 15 http://localhost
sudo docker compose start db
sudo docker compose up -d --wait
curl -i -s -m 15 http://localhost
```

<p align="center">
  <img src="Screenshots/ss-34-db-failure-test.png" alt="Exhibit 34 - Database failure" width="850"><br>
  <em>Exhibit 34 — <code>503 Database not connected</code>, then <code>200</code> with count 11</em>
</p>

### Step 25 — Restart the VM ✅

```
az vm restart -g rg-cie-p07-docker -n vm-cie-p07 && sleep 60 && curl -i -m 15 http://<VM_PUBLIC_IP>
```

<p align="center">
  <img src="Screenshots/ss-35-reboot-recovery.png" alt="Exhibit 35 - Reboot recovery" width="850"><br>
  <em>Exhibit 35 — <code>200 OK</code> and count 12, with no manual container start</em>
</p>

### Step 26 — Try SSH from a different address ✅

```
timeout 8 bash -c '</dev/tcp/<VM_PUBLIC_IP>/22' && echo "SSH OPEN" || echo "SSH BLOCKED"
```

<p align="center">
  <img src="Screenshots/ss-36-ssh-blocked.png" alt="Exhibit 36 - SSH blocked" width="850"><br>
  <em>Exhibit 36 — Cloud Shell is not the allowed address: <code>SSH BLOCKED</code></em>
</p>

---

<a id="cleanup"></a>
## 🧹 Cleanup

### Step 27 — Delete the resource group and prove it ✅

```
az group delete -n rg-cie-p07-docker --yes && az group exists -n rg-cie-p07-docker
```

<p align="center">
  <img src="Screenshots/ss-37-rg-deleted.png" alt="Exhibit 37 - Cleanup proof" width="850"><br>
  <em>Exhibit 37 — <code>false</code>: the resource group no longer exists</em>
</p>

Details are in [`commands/cleanup.md`](commands/cleanup.md).

---

<a id="coverage-snapshot"></a>
## 🌟 Coverage Snapshot

| 🛡️ Area | ✅ Status | 📌 Detail |
|---|---|---|
| Image build and health check | Tested | Exhibits 13 and 14 |
| Two-container app | Tested | Exhibit 16 |
| Data persistence | Tested | Exhibit 17 |
| Registry push, pull and run | Tested | Exhibits 25 to 28 |
| Public access on port 80 | Tested | Exhibits 30 and 31 |
| Database failure handling | Tested | Exhibit 34 |
| Restart recovery | Tested | Exhibit 35 |
| SSH restriction | Tested | Exhibit 36 |
| Cleanup | Proven | Exhibit 37 |

---

<a id="challenges-fixes"></a>
## ⚠️ Challenges & Fixes

| ❌ Challenge | ✅ Fix |
|---|---|
| PowerShell could not load `System.Management.Automation` | Used Command Prompt for SSH. PowerShell was not repaired (Exhibit 4) |
| First SSH attempt closed the connection | A second attempt worked. Cause not confirmed (Exhibit 9) |
| `MissingSubscriptionRegistration` for ACR | Registered the provider (Exhibits 18 and 19) |
| First ACR login could not reach the registry | Checked DNS and `/v2/`, then retried. Cause not confirmed (Exhibits 22 to 24) |
| The page did not open in my PC browser 📝 | `curl` from the same PC returned 200, so the app was reachable. The browser cause was not investigated (Exhibit 31) |

---

<a id="what-i-learned"></a>
## 🧠 What I Learned

- **A container starting is not the same as a service being ready.** `service_healthy` makes the app wait for MySQL.
- **Volumes keep data.** Containers were recreated and the visit count did not reset.
- **A managed identity avoids stored registry passwords.** The admin user stayed disabled.
- **Test the failure, not only the success.** Stopping the database showed the 503 path working.
- **Test a firewall rule from a blocked source.** Reading the rule is not the same proof.

---

<a id="skills-demonstrated"></a>
## 🛠️ Skills Demonstrated

- Writing a Dockerfile with a non-root user
- Running a multi-container app with Docker Compose, health checks, restart policies and volumes
- Pushing and pulling images with Azure Container Registry
- Using a VM managed identity with an Azure role
- Restricting SSH with a network security group
- Troubleshooting DNS and HTTPS reachability
- Deleting lab resources and proving it

---

<a id="screenshot-index"></a>
## 🖼️ Screenshot Index

| # | File | Shows |
|:---:|---|---|
| 1 | `ss-01-quota-check.png` | vCPU quota and existing resource groups |
| 2 | `ss-02-existing-vm-check.png` | Existing VM is deallocated |
| 3 | `ss-03-resource-group.png` | Resource group with tags |
| 4 | `ss-04-powershell-error-cmd-ssh.png` | PowerShell error; SSH client checked in CMD |
| 5 | `ss-05-dism-error-740.png` | DISM and sfc need elevation |
| 6 | `ss-06-nsg-rules.png` | NSG rules for ports 22 and 80 |
| 7 | `ss-07-ssh-key.png` | SSH key pair created |
| 8 | `ss-08-vm-created.png` | VM running with system-assigned identity |
| 9 | `ss-09-ssh-login.png` | SSH login to the VM |
| 10 | `ss-10-docker-install.png` | Docker and Compose installed |
| 11 | `ss-11-docker-verify.png` | Versions and hello-world |
| 12 | `ss-12-app-files.png` | Application files and Dockerfile |
| 13 | `ss-13-image-build.png` | Image cie-p07-app:v1 built |
| 14 | `ss-14-app-health-check.png` | Single container health check |
| 15 | `ss-15-compose-config.png` | Compose configuration check |
| 16 | `ss-16-compose-running.png` | App and database running |
| 17 | `ss-17-data-persistence.png` | Data kept across recreate |
| 18 | `ss-18-acr-provider-error.png` | ACR provider not registered |
| 19 | `ss-19-acr-provider-registered.png` | Provider registered |
| 20 | `ss-20-acr-created.png` | ACR Basic, admin disabled |
| 21 | `ss-21-acrpush-role.png` | AcrPush role |
| 22 | `ss-22-acr-login-error.png` | First ACR login failure |
| 23 | `ss-23-acr-dns-check.png` | DNS and HTTPS reachability (401) |
| 24 | `ss-24-acr-login.png` | Login succeeded with managed identity |
| 25 | `ss-25-acr-push.png` | Image pushed |
| 26 | `ss-26-acr-tags.png` | Tag v1 listed in ACR |
| 27 | `ss-27-acr-pull.png` | Image pulled from ACR |
| 28 | `ss-28-acr-run.png` | App running from the ACR image |
| 29 | `ss-29-public-url.png` | VM public URL |
| 30 | `ss-30-public-test.png` | HTTP 200 from Cloud Shell |
| 31 | `ss-31-public-test-pc.png` | HTTP 200 from Windows |
| 32 | `ss-32-app-code.png` | app.py and requirements.txt |
| 33 | `ss-33-compose-file.png` | compose.yaml |
| 34 | `ss-34-db-failure-test.png` | 503 on database stop, then recovery |
| 35 | `ss-35-reboot-recovery.png` | Recovery after VM restart |
| 36 | `ss-36-ssh-blocked.png` | SSH blocked from Cloud Shell |
| 37 | `ss-37-rg-deleted.png` | Resource group deleted |

---

<a id="repo-structure"></a>
## 📁 Repo Structure

```text
Cloud-Infrastructure-Engineering/
`-- Azure/
    `-- 07-docker-containerization-azure/
        |-- README.md
        |-- Docker-INDEX.md
        |-- app/
        |   |-- Dockerfile
        |   |-- app.py
        |   |-- compose.yaml
        |   |-- requirements.txt
        |   |-- .env.example
        |   `-- .gitignore
        |-- commands/
        |   |-- commands.md
        |   `-- cleanup.md
        `-- Screenshots/
            |-- ss-01-quota-check.png
            |-- ss-02-existing-vm-check.png
            |-- ss-03-resource-group.png
            |-- ss-04-powershell-error-cmd-ssh.png
            |-- ss-05-dism-error-740.png
            |-- ss-06-nsg-rules.png
            |-- ss-07-ssh-key.png
            |-- ss-08-vm-created.png
            |-- ss-09-ssh-login.png
            |-- ss-10-docker-install.png
            |-- ss-11-docker-verify.png
            |-- ss-12-app-files.png
            |-- ss-13-image-build.png
            |-- ss-14-app-health-check.png
            |-- ss-15-compose-config.png
            |-- ss-16-compose-running.png
            |-- ss-17-data-persistence.png
            |-- ss-18-acr-provider-error.png
            |-- ss-19-acr-provider-registered.png
            |-- ss-20-acr-created.png
            |-- ss-21-acrpush-role.png
            |-- ss-22-acr-login-error.png
            |-- ss-23-acr-dns-check.png
            |-- ss-24-acr-login.png
            |-- ss-25-acr-push.png
            |-- ss-26-acr-tags.png
            |-- ss-27-acr-pull.png
            |-- ss-28-acr-run.png
            |-- ss-29-public-url.png
            |-- ss-30-public-test.png
            |-- ss-31-public-test-pc.png
            |-- ss-32-app-code.png
            |-- ss-33-compose-file.png
            |-- ss-34-db-failure-test.png
            |-- ss-35-reboot-recovery.png
            |-- ss-36-ssh-blocked.png
            `-- ss-37-rg-deleted.png
```

<div align="center">

☁️ **[Microsoft Azure](https://azure.microsoft.com)** · 🐳 **[Docker documentation](https://docs.docker.com/)** · 📦 **[Azure Container Registry](https://learn.microsoft.com/azure/container-registry/)**

</div>
